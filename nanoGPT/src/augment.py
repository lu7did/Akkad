"""NanoGPT as the sole hypothesis generator; one restricted Stockfish search. No training.

All times are wall-clock milliseconds. The final search ranks roots jointly;
no comparison between CP from unrelated root searches is made.
"""
import math, re, threading, time
from decimal import Decimal
from backend import sync
from worker import ProposalWorker
from RAG_retriever import emergency_candidates
from RAG_retriever import engine_path, candidate_rows

VERSION='0.1.30'

def parse_k(value):
    """Positive integer, * or percentage in [0,100]. No silent clipping of syntax."""
    text=str(value).strip()
    if text=='*': return text
    if re.fullmatch(r'[0-9]+(?:\.[0-9]+)?%',text):
        pct=Decimal(text[:-1])
        if 0<=pct<=100:
            canonical=format(pct,'f'); return (canonical.rstrip('0').rstrip('.') if '.' in canonical else canonical)+'%'
    elif re.fullmatch(r'[0-9]+',text):
        n=int(text)
        if n>0: return n
    raise ValueError('K must be a positive integer, * or percentage 0..100%')

def resolve_k(spec,n):
    spec=parse_k(spec)
    if n<0: raise ValueError('negative legal count')
    if not n: return 0
    if spec=='*': return n
    if isinstance(spec,str):
        # Exact rational arithmetic, round half-up; at least one when moves exist.
        num,den=Decimal(spec[:-1]).as_integer_ratio()
        k=(2*n*num+100*den)//(200*den)
        return min(n,max(1,k))
    return min(n,spec)

def legal_domain(board,allowed=None):
    legal={m.uci() for m in board.legal_moves}
    if allowed is None: return sorted(legal)
    return sorted(legal & {m.uci() for m in allowed})

def ordered(logp,m):
    if not logp or any(not math.isfinite(v) for v in logp.values()): raise ValueError('invalid sequence scores')
    return sorted(logp,key=lambda a:(-logp[a],a))[:m]

def checkpoint(deadline, stop):
    if stop is not None and stop.is_set(): raise TimeoutError('LLM cancelled')
    if deadline is not None and time.monotonic()>=deadline: raise TimeoutError('LLM deadline')

class Proposer:
    """Exact full-sequence UCI scoring on a persistent accelerator worker."""
    def __init__(self,model,m=5,*,capture_all=False):
        self.model=model; self.m=parse_k(m); self.capture_all=capture_all; self.worker=ProposalWorker()
    def close(self): return self.worker.close()
    def submit(self,board,allowed=None,deadline=None,stop=None,*,k=None):
        moves=legal_domain(board,allowed)
        fen=board.fen(en_passant='fen')
        limit=resolve_k(self.m if k is None else k,len(moves))
        return self.worker.submit(lambda cancel:self._compute(fen,moves,deadline,cancel,limit),deadline,stop)
    def propose(self,board,allowed=None,deadline=None,stop=None,*,k=None):
        return self.submit(board,allowed,deadline,stop,k=k).wait()
    def _compute(self,fen,moves,deadline,stop,k):
        start=time.monotonic(); checkpoint(deadline,stop)
        if not moves: raise ValueError('no legal candidates')
        scores={}
        for i in range(0,len(moves),self.model.batch):
            checkpoint(deadline,stop)
            scores.update(self.model.scores(fen,moves[i:i+self.model.batch]))
        sync(self.model.device); checkpoint(deadline,stop)
        if set(scores)!=set(moves): raise ValueError('incomplete legal-move scores')
        ranking=ordered(scores,len(moves)); top=ranking[:k]
        result=dict(moves=top,logp={m:scores[m] for m in top},method='exact',legal_n=len(moves),ms=(time.monotonic()-start)*1000,sequences=len(moves))
        if self.capture_all: result['all_logp']={m:scores[m] for m in ranking}
        return result

class LocalSearch:
    """Persistent local Stockfish; fresh game for every analysis (no TT carry).
    Single-PV search on the neural roots, not separate incomparable CP.
    """
    def __init__(self,path,threads=1,hash_mb=16):
        self.path=engine_path(path); self.threads=threads; self.hash_mb=hash_mb; self.engine=None; self.lock=threading.Lock(); self.closed=False
    def _open(self):
        import chess.engine
        if self.engine is None:
            self.engine=chess.engine.SimpleEngine.popen_uci(self.path,timeout=5)
            self.engine.configure({'Threads':self.threads,'Hash':self.hash_mb})
        return self.engine
    def warm(self,board,roots):
        self.search(board,roots,1,1000,2)
    def search(self,board,roots,k,ms,depth=None,*,nodes=None,mate=None):
        import chess, chess.engine
        if ms<1: raise TimeoutError('no search budget')
        if not self.lock.acquire(False): raise TimeoutError('local verifier busy')
        try:
            if self.closed: raise RuntimeError('local verifier closed')
            eng=self._open(); eng.timeout=1.0
            if roots is None: raise ValueError('neural roots required')
            allowed=[chess.Move.from_uci(m) for m in roots]
            if not allowed or len(set(allowed))!=len(allowed) or any(m not in board.legal_moves for m in allowed): raise ValueError('invalid verification roots')
            info=eng.analyse(board,chess.engine.Limit(time=ms/1000,depth=depth,nodes=nodes,mate=mate),multipv=min(k,len(allowed)),root_moves=allowed,game=object())
            rows=candidate_rows(info,board)
            if not rows or any(r['move'] not in {m.uci() for m in allowed} for r in rows): raise RuntimeError('invalid local search result')
            return rows
        except Exception:
            if self.engine is not None: self.engine.close(); self.engine=None
            raise
        finally: self.lock.release()
    def close(self):
        self.closed=True
        if self.engine is not None:
            # close() is nonblocking and safe if a timed-out search is still running.
            self.engine.close(); self.engine=None
    def __enter__(self): return self
    def __exit__(self,*exc): self.close()

def run_guided_search(board,proposer,verify,k=5,budget_ms=250,reserve_ms=15,allowed=None,stop=None,publish=None,deadline=None):
    """Rank all allowed legal moves, then search only the top K roots once.

    No unrestricted Stockfish fallback: an omitted neural move cannot win
    this search. On verifier failure use neural Top 1 without invented CP;
    on neural failure use an explicitly labelled legal emergency move.
    """
    start=time.monotonic(); deadline=min(deadline,start+budget_ms/1000) if deadline is not None else start+budget_ms/1000
    allowed_moves=legal_domain(board,allowed); allowed_set=set(allowed_moves)
    k_spec=parse_k(k); k=resolve_k(k_spec,len(allowed_moves))
    stop=stop or threading.Event(); publish=publish or (lambda rows,source:None)
    result=dict(k_requested=k_spec,k=k,legal_n=len(allowed_moves),roots=[],llm_ms=0.,verify_ms=0.,rows=[],source='terminal',reason='terminal',verified=False,fallback=False,errors=[])
    def left(): return int((deadline-time.monotonic())*1000-reserve_ms)
    def expired(): return stop.is_set() or time.monotonic()>=deadline
    def finish():
        result['wall_ms']=(time.monotonic()-start)*1000; result['deadline_miss']=time.monotonic()>deadline
        result['move']=result['rows'][0]['move'] if result['rows'] else None
        return result
    if not allowed_moves: return finish()
    try: emergency=[r for r in emergency_candidates(board,max(1,board.legal_moves.count())) if r['move'] in allowed_set]
    except (AttributeError,TypeError): emergency=[]
    if not emergency: emergency=[dict(move=allowed_moves[0],rank=1,cp=None,mate=None)]
    result.update(rows=emergency[:1],source='legal_fallback',reason='proposal_failed',fallback=True)
    # Preserve the validated proposal time cap from v0.1.28; leave time for search.
    proposal_end=min(deadline-reserve_ms/1000-.010,start+budget_ms*.65/1000)
    ticket=None
    try:
        t=time.monotonic()
        try:
            if expired() or left()<5: raise TimeoutError('no proposal budget')
            ticket=proposer.submit(board,allowed,proposal_end,stop,k=k)
            p=ticket.wait(proposal_end)
            roots=list(p['moves']); result['llm_ms']=(time.monotonic()-t)*1000
            if len(roots)!=min(k,len(allowed_moves)) or len(set(roots))!=len(roots) or not set(roots)<=allowed_set:
                raise ValueError('invalid/incomplete neural Top K')
            if expired(): raise TimeoutError('proposal deadline')
            result['roots']=roots; result['proposal']=p
            neural_rows=[dict(move=m,rank=i+1,cp=None,mate=None,depth=None,nodes=None,pv=[m]) for i,m in enumerate(roots)]
            result.update(rows=neural_rows,source='neural_fallback',reason='verification_no_budget')
            publish(neural_rows,'neural_fallback')
        except Exception as exc:
            result['llm_ms']=(time.monotonic()-t)*1000
            result['errors'].append('proposal: '+(str(exc) or type(exc).__name__))
            return finish()
        if expired() or left()<5: return finish()
        t=time.monotonic()
        try:
            result['verification_budget_ms']=left()
            verified=verify(roots,result['verification_budget_ms'])
            result['verify_ms']=(time.monotonic()-t)*1000
            if expired(): raise TimeoutError('verification deadline')
            if not verified or any(r['move'] not in set(roots) for r in verified): raise ValueError('verification escaped neural roots')
            result.update(rows=verified,source='guided_verified',reason='verified',verified=True,fallback=False)
            publish(verified,'guided_verified')
        except Exception as exc:
            result['verify_ms']=(time.monotonic()-t)*1000
            result['errors'].append('verification: '+(str(exc) or type(exc).__name__))
            result.update(reason='verification_failed',fallback=True)
        return finish()
    finally:
        if ticket is not None:
            if not ticket.done.is_set(): ticket.cancel()
            result.update(ticket.metrics())
