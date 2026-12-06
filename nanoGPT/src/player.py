#!/usr/bin/env python3
"""NanoGPT-RAG UCI: neural Top K followed by one restricted Stockfish search."""
import argparse, json, sys, threading, time
from pathlib import Path
from backend import NanoGPT, ASSETS
from augment import Proposer, LocalSearch, run_guided_search, parse_k, resolve_k, legal_domain
from RAG_common import positive
from RAG_retriever import emergency_candidates

def log(message):
    print('[NanoGPT]' + ' ' + message, file=sys.stderr, flush=True)

VERSION='0.1.31'

GO_KEYS={'searchmoves','ponder','wtime','btime','winc','binc','movestogo','depth','nodes','mate','movetime','infinite'}

def parse_go(parts,board,default_timeout,default_depth):
    import chess
    data={}; i=0
    while i<len(parts):
        key=parts[i]; i+=1
        if key in ('ponder','infinite'): data[key]=True
        elif key=='searchmoves':
            moves=[]
            while i<len(parts) and parts[i] not in GO_KEYS:
                m=chess.Move.from_uci(parts[i]); i+=1
                if m in board.legal_moves and m not in moves: moves.append(m)
            data[key]=moves
        elif key in GO_KEYS:
            if i>=len(parts): raise ValueError('missing go value: '+key)
            data[key]=int(parts[i]); i+=1
            if key in ('depth','nodes','mate','movestogo') and data[key]<1: raise ValueError('invalid go limit: '+key)
    limit=default_timeout
    if 'movetime' in data: limit=min(limit,max(1,data['movetime']))
    elif ('wtime' if board.turn else 'btime') in data:
        clock=max(0,data['wtime' if board.turn else 'btime']); inc=max(0,data.get('winc' if board.turn else 'binc',0))
        limit=min(limit,max(1,int(min(max(1,clock-20),clock/max(1,data.get('movestogo',30))+.5*inc))))
    return data,limit,max(1,min(default_depth,data.get('depth',default_depth)))

class Search:
    def __init__(self,board,data,budget,depth,k,multipv):
        self.board=board; self.data=data; self.budget=budget; self.depth=depth; self.k_requested=parse_k(k); self.multipv=multipv
        self.start=time.monotonic(); self.deadline=self.start+budget/1000
        self.stop=threading.Event(); self.lock=threading.Lock(); self.done=False; self.result=None
        self.hold=bool(data.get('ponder') or data.get('infinite')); self.timer=None; self.work_complete=False
        self.roots=data.get('searchmoves'); self.allowed_moves=legal_domain(board,self.roots)
        self.legal_n=len(self.allowed_moves); self.k=resolve_k(self.k_requested,self.legal_n); self.emitted=None
        allowed_set=set(self.allowed_moves)
        rows=[r for r in emergency_candidates(board,max(1,board.legal_moves.count())) if r['move'] in allowed_set][:self.k]
        self.fallback=[(r, None) for r in rows]

class UCI:
    def __init__(self,args):
        import chess
        self.a=args
        self.board=chess.Board(); self.k=args.k; self.multipv=1; self.search=None
        self.output_lock=threading.Lock(); self.closing=False; self.search_threads=[]
    def send(self,line):
        with self.output_lock:
            if not self.closing: print(line,flush=True)
    def finish(self,job,force=False):
        with job.lock:
            if job.done or (job.hold and not force): return
            job.done=True; job.stop.set()
            if job.timer: job.timer.cancel()
            ranked,source=job.result if job.result is not None else (job.fallback,'legal_fallback')
            elapsed=max(0,round((time.monotonic()-job.start)*1000))
            job.emitted=dict(move=ranked[0][0]['move'] if ranked else None,source=source,elapsed_ms=elapsed,rows=[r for r,_ in ranked[:job.multipv]])
            self.send(f'info string guided k_requested={getattr(job,"k_requested",job.k)} k={job.k} legal={getattr(job,"legal_n","unknown")} source={source} elapsed_ms={elapsed}')
            if ranked:
                for i,(row,prob) in enumerate(ranked[:job.multipv],1):
                    fields=['info','multipv',str(i),'time',str(elapsed)]
                    if row.get('depth') is not None: fields+=['depth',str(row['depth'])]
                    if row.get('mate') is not None: fields+=['score','mate',str(row['mate'])]
                    elif row.get('cp') is not None: fields+=['score','cp',str(row['cp'])]
                    if row.get('cp') is not None or row.get('mate') is not None:
                        if row.get('lowerbound'): fields+=['lowerbound']
                        elif row.get('upperbound'): fields+=['upperbound']
                    # Nodes are Stockfish search nodes, not Transformer nodes; never sum MultiPV rows.
                    if row.get('nodes') is not None:
                        fields+=['nodes',str(row['nodes']),'nps',str(int(row['nodes']*1000/max(1,elapsed)))]
                    fields+=['pv',row['move']]; self.send(' '.join(fields))
                    log(f"policy rank={i} move={row['move']} probability={prob} source={source} score_source={'stockfish' if source=='guided_verified' else 'none'}")
                self.send('bestmove '+ranked[0][0]['move'])
            else: self.send('bestmove 0000')
            log(f'search source={source} elapsed_ms={elapsed} candidates={len(ranked)}')
    def cancel(self,emit=True):
        job=self.search
        if job:
            if emit: self.finish(job,True)
            else:
                with job.lock:
                    job.done=True; job.stop.set()
                    if job.timer: job.timer.cancel()
            self.search=None
    def position(self,parts):
        import chess
        if not parts: raise ValueError('missing position')
        if parts[0]=='startpos': board=chess.Board(); rest=parts[1:]
        elif parts[0]=='fen':
            if len(parts)<7: raise ValueError('six FEN fields required')
            board=chess.Board(' '.join(parts[1:7])); rest=parts[7:]
        else: raise ValueError('invalid position')
        if not board.is_valid(): raise ValueError('invalid FEN')
        if rest:
            if rest[0]!='moves': raise ValueError('expected moves')
            for move in rest[1:]: board.push_uci(move)
        self.cancel(False); self.board=board
    def go(self,parts):
        self.cancel(); data,budget,depth=parse_go(parts,self.board,self.a.timeout,self.a.depth)
        job=self.search=Search(self.board.copy(),data,budget,depth,self.k,self.multipv)
        if not job.hold:
            job.timer=threading.Timer(max(0,job.deadline-time.monotonic()),self.finish,args=(job,True)); job.timer.daemon=True; job.timer.start()
        self.search_threads=[t for t in self.search_threads if t.is_alive()]
        worker=threading.Thread(target=self.run_search,args=(job,),daemon=True); self.search_threads.append(worker); worker.start()
    def drain_searches(self,timeout=3.):
        deadline=time.monotonic()+timeout
        for t in self.search_threads: t.join(max(0.,deadline-time.monotonic()))
    def ponderhit(self):
        job=self.search
        if job:
            with job.lock: job.hold=False; ready=job.work_complete
            if ready: self.finish(job)
            else:
                job.timer=threading.Timer(max(0,job.deadline-time.monotonic()),self.finish,args=(job,True)); job.timer.daemon=True; job.timer.start()
    def option(self,parts):
        if not parts or parts[0]!='name' or 'value' not in parts: return
        i=parts.index('value'); name=' '.join(parts[1:i]).lower(); val=' '.join(parts[i+1:])
        if name=='multipv': self.multipv=max(1,min(16,int(val)))
        elif name=='rag k': self.k=parse_k(val)
    def loop(self):
        for line in sys.stdin:
            parts=line.strip().split()
            if not parts: continue
            cmd=parts[0]; args=parts[1:]
            try:
                if cmd=='uci':
                    self.send('id name NanoGPT-RAG '+VERSION); self.send('id author Akkad')
                    self.send('option name MultiPV type spin default 1 min 1 max 16')
                    self.send(f'option name RAG K type string default {self.k}'); self.send('uciok')
                elif cmd=='isready': self.send('readyok')
                elif cmd=='setoption': self.option(args)
                elif cmd=='position': self.position(args)
                elif cmd=='ucinewgame': self.cancel(False); self.board.reset()
                elif cmd=='go': self.go(args)
                elif cmd=='stop': self.cancel()
                elif cmd=='ponderhit': self.ponderhit()
                elif cmd=='quit': break
                elif cmd in ('debug','register'): pass
                else: log('ignored command '+cmd)
            except Exception as exc:
                log(f'{cmd}: {exc}')
                if cmd=='go': self.send('bestmove 0000')
        self.cancel(False); self.closing=True


class Engine(UCI):
    def __init__(self,a,backend,verifier,auditor=None):
        super().__init__(a)
        self.backend=backend; self.verifier=verifier; self.auditor=auditor
        self.proposer=Proposer(backend,a.k,capture_all=True) if auditor is not None else Proposer(backend,a.k)
    def run_search(self,job):
        auditor=getattr(self,'auditor',None); audit_key=None; result=None; failure=None
        try:
            if auditor is not None:
                # Start the independent reference before submitting the neural job.
                try: audit_key=auditor.begin(job.board,job.allowed_moves,job.k_requested,job.k)
                except Exception as exc: log('AUDIT START ERROR: '+str(exc))
            if not job.fallback:
                with job.lock: job.result=([],'terminal')
                return
            def verify(roots,ms):
                return self.verifier.search(job.board,roots,job.multipv,ms,job.depth,nodes=job.data.get('nodes'),mate=job.data.get('mate'))
            def publish(rows,source):
                with job.lock:
                    if not job.done: job.result=([(r,None) for r in rows],source)
            result=run_guided_search(job.board,self.proposer,verify,k=getattr(job,'k_requested',job.k),budget_ms=job.budget,reserve_ms=self.a.reserve_ms,allowed=job.roots,stop=job.stop,publish=publish,deadline=job.deadline)
            with job.lock:
                if not job.done:
                    self.send('info string guided '+result['reason']+' k_requested='+str(getattr(job,'k_requested',job.k))+' k='+str(job.k)+' roots='+str(len(result['roots']))+' llm_ms='+str(round(result['llm_ms'],1))+' sf_ms='+str(round(result['verify_ms'],1))+' source='+str(result['source']))
            log('guided '+json.dumps(result,separators=(',',':'),allow_nan=False))
        except Exception as exc:
            failure=str(exc) or type(exc).__name__; log('NanoGPT search failed: '+failure)
        finally:
            with job.lock: job.work_complete=True
            self.finish(job)
            if auditor is not None and audit_key is not None:
                # Audit never waits on the UCI path. Preserve the emitted move,
                # not just an analysis that arrived after the watchdog.
                try:
                    with job.lock: emitted=getattr(job,'emitted',None)
                    game=dict(status='finished' if result is not None else 'terminal_or_failed',emitted=emitted,error=failure)
                    if result is not None:
                        game.update(result); proposal=game.pop('proposal',{})
                        game['all_logp']=proposal.get('all_logp'); game['proposal_method']=proposal.get('method')
                    auditor.complete(audit_key,game)
                except Exception as exc: log('AUDIT COMPLETE ERROR: '+str(exc))

def candidate_count(value):
    try: return parse_k(value)
    except ValueError as exc: raise argparse.ArgumentTypeError(str(exc)) from exc

def parser():
    p=argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    p.add_argument('--version',action='version',version=VERSION)
    p.add_argument('--assets',type=Path,default=ASSETS); p.add_argument('--weights')
    p.add_argument('--engine',required=True,help='Single local Stockfish executable'); p.add_argument('--device',default='xpu')
    p.add_argument('--depth',type=positive,default=8,help='Maximum Stockfish search depth (plies)'); p.add_argument('--timeout',type=positive,default=5000)
    p.add_argument('--k',type=candidate_count,default=5,help='Positive integer, *, or percentage of legal moves (e.g. 25%%)'); p.add_argument('--batch',type=positive,default=8)
    p.add_argument('--reserve-ms',type=positive,default=15); p.add_argument('--verify-threads',type=positive,default=1); p.add_argument('--verify-hash',type=positive,default=16)
    p.add_argument('--audit',action='store_true',help='Independent shallow Stockfish reference; append JSON audit')
    p.add_argument('--audit-depth',type=positive,default=4,help='Reference MultiPV depth')
    p.add_argument('--audit-timeout',type=positive,default=1000,help='Reference search time cap in ms (independent of play)')
    return p

def main():
    a=parser().parse_args(); verifier=None; engine=None; auditor=None; reference=None
    try:
        import chess
        backend=NanoGPT(a.assets,a.device,a.batch,a.weights); board=chess.Board()
        log(f'NanoGPT {VERSION} device={backend.device} params={backend.params} k={a.k} depth={a.depth} proposal=exact')
        verifier=LocalSearch(a.engine,a.verify_threads,a.verify_hash)
        if a.audit:
            from audit import Auditor
            from RAG_retriever import engine_path
            reference=LocalSearch(a.engine,1,a.verify_hash)
            # Identify the actual engine binary in addition to the path.
            from backend import sha256
            engine_file=engine_path(a.engine)
            group=dict(depth=a.audit_depth,timeout_ms=a.audit_timeout,threads=1,hash_mb=a.verify_hash,engine=engine_file,engine_sha256=sha256(engine_file),model=backend.signature,domain='UCI-allowed-legal-moves')
            config=dict(comparison_group=group,version=VERSION,k_requested=a.k,play_depth=a.depth,play_timeout_ms=a.timeout,play_threads=a.verify_threads,play_hash_mb=a.verify_hash,reserve_ms=a.reserve_ms)
            # Warm reference separately, outside any timed game.
            try: reference.warm(board,legal_domain(board))
            except Exception as exc: log('AUDIT WARM ERROR: '+str(exc))
            auditor=Auditor(reference,a.audit_depth,a.audit_timeout,config,log)
        engine=Engine(a,backend,verifier,auditor)
        # Warm the same persistent worker and single Stockfish used during play.
        warm=engine.proposer.propose(board,k=a.k)
        verifier.warm(board,warm['moves'])
        engine.loop()
    finally:
        if engine is not None:
            if not engine.proposer.close(): log('NanoGPT worker still draining at shutdown')
        if verifier: verifier.close()
        if auditor:
            if engine is not None: engine.drain_searches()
            auditor.close()
        elif reference: reference.close()
if __name__=='__main__': main()
