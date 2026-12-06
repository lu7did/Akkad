"""KinGPT as hypothesis generator, local UCI search as verifier. No training.

All times are wall-clock milliseconds. The final search ranks roots jointly;
no comparison between CP from unrelated root searches is made.
"""
import math, threading, time
from KinGPT_backend import sync
from KinGPT_worker import ProposalWorker
from RAG_retriever import emergency_candidates
from RAG_retriever import engine_path, candidate_rows

VERSION='0.1.27'

def ordered(logp,m):
    if not logp or any(not math.isfinite(v) for v in logp.values()): raise ValueError('invalid sequence scores')
    return sorted(logp,key=lambda a:(-logp[a],a))[:m]

def union(first,second):
    return list(dict.fromkeys([*first,*second]))

def checkpoint(deadline, stop):
    if stop is not None and stop.is_set(): raise TimeoutError('LLM cancelled')
    if deadline is not None and time.monotonic()>=deadline: raise TimeoutError('LLM deadline')

class Proposer:
    """Exact full-sequence UCI scoring on a persistent accelerator worker."""
    def __init__(self,model,m=5):
        self.model=model; self.m=m; self.worker=ProposalWorker()
    def close(self): return self.worker.close()
    def submit(self,board,allowed=None,deadline=None,stop=None):
        moves=sorted(m.uci() for m in (board.legal_moves if allowed is None else allowed))
        fen=board.fen(en_passant='fen')
        return self.worker.submit(lambda cancel:self._compute(fen,moves,deadline,cancel),deadline,stop)
    def propose(self,board,allowed=None,deadline=None,stop=None):
        return self.submit(board,allowed,deadline,stop).wait()
    def _compute(self,fen,moves,deadline,stop):
        start=time.monotonic(); checkpoint(deadline,stop)
        if not moves: raise ValueError('no legal candidates')
        scores={}
        for i in range(0,len(moves),self.model.batch):
            checkpoint(deadline,stop)
            scores.update(self.model.scores(fen,moves[i:i+self.model.batch]))
        sync(self.model.device); checkpoint(deadline,stop)
        top=ordered(scores,self.m)
        return dict(moves=top,logp={m:scores[m] for m in top},method='exact',legal_n=len(moves),ms=(time.monotonic()-start)*1000,sequences=len(moves))

class LocalSearch:
    """Persistent local Stockfish; fresh game for every analysis (no TT carry).
    Single-PV verification on the entire union, not separate incomparable CP.
    """
    def __init__(self,path,threads=1,hash_mb=16):
        self.path=engine_path(path); self.threads=threads; self.hash_mb=hash_mb; self.engine=None; self.lock=threading.Lock(); self.closed=False
    def _open(self):
        import chess.engine
        if self.engine is None:
            self.engine=chess.engine.SimpleEngine.popen_uci(self.path,timeout=5)
            self.engine.configure({'Threads':self.threads,'Hash':self.hash_mb})
        return self.engine
    def warm(self,board):
        self.search(board,None,1,20,2)
    def search(self,board,roots,k,ms,depth=None):
        import chess, chess.engine
        if ms<1: raise TimeoutError('no search budget')
        if not self.lock.acquire(False): raise TimeoutError('local verifier busy')
        try:
            if self.closed: raise RuntimeError('local verifier closed')
            eng=self._open(); eng.timeout=1.0
            allowed=list(board.legal_moves) if roots is None else [chess.Move.from_uci(m) for m in roots]
            if not allowed or len(set(allowed))!=len(allowed) or any(m not in board.legal_moves for m in allowed): raise ValueError('invalid verification roots')
            info=eng.analyse(board,chess.engine.Limit(time=ms/1000,depth=depth),multipv=min(k,len(allowed)),root_moves=allowed if roots is not None else None,game=object())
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

def run_augment(board,proposer,retrieve,verify,budget_ms=250,reserve_ms=15,frac=.4,allowed=None,stop=None,publish=None,deadline=None):
    """Concurrent generation, single joint verification, progressive legal fallback."""
    start=time.monotonic(); deadline=min(deadline,start+budget_ms/1000) if deadline is not None else start+budget_ms/1000
    allowed_moves=sorted(m.uci() for m in (board.legal_moves if allowed is None else allowed)); allowed_set=set(allowed_moves)
    if not allowed_moves: return dict(move=None,rows=[],reason='terminal',wall_ms=0)
    stop=stop or threading.Event(); publish=publish or (lambda rows,source:None)
    result=dict(mode='augment',first=None,source=None,sf=[],llm=[],roots=[],retrieve_ms=0.,llm_ms=0.,verify_ms=0.,rows=[],reason='no_result',fallback=False,errors=[])
    def left(): return int((deadline-time.monotonic())*1000-reserve_ms)
    def expired(): return stop.is_set() or time.monotonic()>=deadline
    def finish():
        result['wall_ms']=(time.monotonic()-start)*1000; result['deadline_miss']=time.monotonic()>deadline; result['move']=result['rows'][0]['move'] if result['rows'] else None
        result['emergency']=str(result['source']).startswith('legal_fallback')
        if result['emergency']: result['fallback']=True
        return result
    def accept(rows,source):
        if not rows or any(r['move'] not in allowed_set for r in rows): raise ValueError('invalid output roots')
        result['rows']=rows; result['source']=source; publish(rows,source)
    search_end=min(deadline-reserve_ms/1000,start+budget_ms*frac/1000)
    proposal_end=min(deadline-reserve_ms/1000-.010,start+budget_ms*.65/1000)
    try: emergency=[r for r in emergency_candidates(board,len(allowed_moves)) if r['move'] in allowed_set]
    except (AttributeError,TypeError): emergency=[]
    if not emergency: emergency=[dict(move=allowed_moves[0],rank=1,cp=None,mate=None)]
    result.update(rows=emergency[:1],source='legal_fallback',emergency=False,llm_degraded=False,verified=False)
    ticket=None; proposal_error=None
    try: ticket=proposer.submit(board,allowed,proposal_end,stop)
    except Exception as exc: proposal_error=exc
    try:
        t=time.monotonic()
        try:
            rows,source=retrieve(search_end)
            result['retrieve_ms']=(time.monotonic()-t)*1000; result['sf_rows']=rows; result['retrieval_source']=source; result['sf']=[r['move'] for r in rows]; result['first']=rows[0]['move'] if rows else None
            if expired(): raise TimeoutError('retrieval deadline')
            accept(rows,source+'_provider_first')
            if source in ('terminal','legal_fallback'): result.update(reason='provider_unavailable',fallback=True); return finish()
        except Exception as exc:
            result['retrieve_ms']=(time.monotonic()-t)*1000; result['errors'].append('retrieval: '+str(exc)); result.update(reason='retrieval_failed',fallback=True); return finish()
        t=time.monotonic()
        try:
            if proposal_error is not None: raise proposal_error
            p=ticket.wait(proposal_end)
            result['llm_ms']=(ticket.ended-ticket.submitted)*1000
            if not p['moves'] or len(set(p['moves']))!=len(p['moves']) or not set(p['moves'])<=allowed_set: raise ValueError('invalid LLM proposal roots')
            if expired(): raise TimeoutError('proposal deadline')
            result['llm']=p['moves']; result['proposal']=p
        except Exception as exc:
            if ticket is not None:
                ticket.cancel(); result['llm_ms']=(min(time.monotonic(),ticket.ended or time.monotonic())-ticket.submitted)*1000
            else: result['llm_ms']=(time.monotonic()-t)*1000
            result['errors'].append('proposal: '+(str(exc) or type(exc).__name__))
            result.update(reason='proposal_failed',fallback=True,llm_degraded=True,llm=[])
            # Retain SF Verify fallback. Do not cancel the search itself.
        roots=union(result['sf'],result['llm']); result['roots']=roots
        if expired() or left()<5:
            result.update(reason='verification_no_budget',fallback=True); return finish()
        t=time.monotonic()
        try:
            result['verification_budget_ms']=left()
            verified=verify(roots,result['verification_budget_ms'])
            result['verify_ms']=(time.monotonic()-t)*1000
            if expired(): raise TimeoutError('verification deadline')
            if any(r['move'] not in set(roots) for r in verified): raise ValueError('verification escaped union')
            accept(verified,('sf_verify' if result['llm_degraded'] else 'augment')+'_verified'); result['reason']='verified'; result['verified']=True
        except Exception as exc:
            result['verify_ms']=(time.monotonic()-t)*1000; result['errors'].append('verification: '+str(exc)); result.update(reason='verification_failed',fallback=True)
        return finish()
    finally:
        if ticket is not None:
            if not ticket.done.is_set():
                result['llm_worker_pending']=True; ticket.cancel()
            result.update(ticket.metrics())
