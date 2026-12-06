#!/usr/bin/env python3
"""KinGPT-RAG UCI: concurrent hypothesis generation and joint Stockfish verification."""
import argparse, json, sys, threading, time
from pathlib import Path
from KinGPT_backend import KinGPT, ASSETS
from KinGPT_augment import Proposer, LocalSearch, run_augment
from RAG_common import positive
from RAG_retriever import emergency_candidates
from RAG_providers import ProviderChain,load_config,log

VERSION='0.1.27'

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
        self.board=board; self.data=data; self.budget=budget; self.depth=depth; self.k=k; self.multipv=multipv
        self.start=time.monotonic(); self.deadline=self.start+budget/1000
        self.stop=threading.Event(); self.lock=threading.Lock(); self.done=False; self.result=None
        self.hold=bool(data.get('ponder') or data.get('infinite')); self.timer=None; self.work_complete=False
        self.roots=data.get('searchmoves'); allowed=list(board.legal_moves) if self.roots is None else self.roots
        rows=[r for r in emergency_candidates(board,max(1,board.legal_moves.count())) if r['move'] in {m.uci() for m in allowed}][:k]
        self.fallback=[(r, None) for r in rows]

class UCI:
    def __init__(self,args,chain):
        import chess
        self.a=args; self.chain=chain
        self.board=chess.Board(); self.k=args.k or chain.k; self.multipv=1; self.search=None
        self.output_lock=threading.Lock(); self.closing=False
    def send(self,line):
        with self.output_lock:
            if not self.closing: print(line,flush=True)
    def finish(self,job,force=False):
        with job.lock:
            if job.done or (job.hold and not force): return
            job.done=True; job.stop.set()
            if job.timer: job.timer.cancel()
            ranked,source=job.result if job.result is not None else (job.fallback,'deadline_fallback')
            elapsed=max(0,round((time.monotonic()-job.start)*1000))
            if ranked:
                for i,(row,prob) in enumerate(ranked[:job.multipv],1):
                    fields=['info','multipv',str(i),'time',str(elapsed)]
                    if row.get('depth') is not None: fields+=['depth',str(row['depth'])]
                    if row.get('mate') is not None: fields+=['score','mate',str(row['mate'])]
                    elif row.get('cp') is not None: fields+=['score','cp',str(row['cp'])]
                    if row.get('cp') is not None or row.get('mate') is not None:
                        if row.get('lowerbound'): fields+=['lowerbound']
                        elif row.get('upperbound'): fields+=['upperbound']
                    # Nodes are provider search nodes, not Transformer nodes; never sum MultiPV rows.
                    if row.get('nodes') is not None:
                        fields+=['nodes',str(row['nodes']),'nps',str(int(row['nodes']*1000/max(1,elapsed)))]
                    fields+=['pv',row['move']]; self.send(' '.join(fields))
                    log(f'policy rank={i} move={row["move"]} probability={prob} source={source} score_source=provider')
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
            job.timer=threading.Timer(budget/1000,self.finish,args=(job,True)); job.timer.daemon=True; job.timer.start()
        threading.Thread(target=self.run_search,args=(job,),daemon=True).start()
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
        elif name=='rag k': self.k=max(1,min(16,int(val)))
    def loop(self):
        for line in sys.stdin:
            parts=line.strip().split()
            if not parts: continue
            cmd=parts[0]; args=parts[1:]
            try:
                if cmd=='uci':
                    self.send('id name KinGPT-RAG '+VERSION); self.send('id author Akkad')
                    self.send('option name MultiPV type spin default 1 min 1 max 16')
                    self.send(f'option name RAG K type spin default {self.k} min 1 max 16'); self.send('uciok')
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
        self.cancel(False); self.closing=True; self.chain.close()


class Engine(UCI):
    def __init__(self,a,chain,backend,verifier):
        super().__init__(a,chain)
        self.backend=backend; self.verifier=verifier
        self.proposer=Proposer(backend,a.llm_k)
    def run_search(self,job):
        try:
            if not job.fallback:
                with job.lock: job.result=([],'terminal')
                return
            if any(x in job.data for x in ('nodes','mate')):
                # Explicit UCI node/mate limits must not trigger a second search.
                # This is a protocol fallback, not a selectable playing policy.
                log('augment bypass: explicit nodes/mate limit')
                response=self.chain.retrieve(job.board,job.k,job.deadline-min(.05,job.budget/1000*.15),job.stop,job.roots,job.depth,job.data.get('nodes'),job.data.get('mate'))
                with job.lock:
                    if not job.done and response['candidates']: job.result=([(r,None) for r in response['candidates']],response['source']+'_provider_first')
                return
            def retrieve(deadline):
                r=self.chain.retrieve(job.board,job.k,deadline,job.stop,job.roots,job.depth)
                return r['candidates'],r['source']
            def verify(roots,ms):
                return self.verifier.search(job.board,roots,1,ms,job.data.get('depth'))
            def publish(rows,source):
                with job.lock:
                    if not job.done: job.result=([(r,None) for r in rows],source)
            result=run_augment(job.board,self.proposer,retrieve,verify,job.budget,self.a.reserve_ms,self.a.retrieve_fraction,job.roots,job.stop,publish,job.deadline)
            with job.lock:
                if not job.done: self.send('info string augment '+result['reason']+' roots='+str(len(result['roots']))+' degraded='+str(int(result.get('llm_degraded',False)))+' emergency='+str(int(result.get('emergency',False)))+' source='+str(result['source']))
            log('augment '+json.dumps(result,separators=(',',':'),allow_nan=False))
        except Exception as exc: log('KinGPT search failed: '+str(exc))
        finally:
            with job.lock: job.work_complete=True
            self.finish(job)

def parser():
    p=argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    p.add_argument('--version',action='version',version=VERSION)
    p.add_argument('--assets',type=Path,default=ASSETS); p.add_argument('--weights')
    p.add_argument('--engine'); p.add_argument('--configure'); p.add_argument('--device',default='xpu')
    p.add_argument('--depth',type=positive,default=8); p.add_argument('--timeout',type=positive,default=5000)
    p.add_argument('--k',type=positive,default=5); p.add_argument('--batch',type=positive,default=8)
    p.add_argument('--verify-engine',help='Local UCI Stockfish for restricted verification; defaults to --engine')
    p.add_argument('--llm-k',type=positive,default=5)
    p.add_argument('--retrieve-fraction',type=float,default=.4)
    p.add_argument('--reserve-ms',type=positive,default=15); p.add_argument('--verify-threads',type=positive,default=1); p.add_argument('--verify-hash',type=positive,default=16)
    return p

def main():
    p=parser(); a=p.parse_args()
    if a.k>16 or a.llm_k>16 or not 0<a.retrieve_fraction<1: p.error('invalid parameters')
    path=a.verify_engine or a.engine
    if not path: p.error('requires --verify-engine or --engine for local verification')
    config=load_config(a.configure,a.engine,a.depth,a.timeout)
    if not config['providers']: p.error('requires --engine or --configure with a Retriever provider')
    chain=ProviderChain(config); verifier=None; engine=None
    try:
        import chess
        backend=KinGPT(a.assets,a.device,a.batch,a.weights); board=chess.Board()
        log(f'KinGPT {VERSION} device={backend.device} params={backend.params} proposal=exact')
        verifier=LocalSearch(path,a.verify_threads,a.verify_hash); verifier.warm(board)
        engine=Engine(a,chain,backend,verifier)
        # Warm the same persistent worker used during play.
        engine.proposer.propose(board)
        if config['providers'][0]['type']=='stockfish':
            spec=config['providers'][0]; old_timeout=spec['timeout']; spec['timeout']=max(5000,old_timeout)
            try:
                warm=chain.retrieve(board,a.k,time.monotonic()+5,depth_limit=a.depth)
                log('augment retrieval warmup source='+warm['source'])
            finally: spec['timeout']=old_timeout
        engine.loop()
    finally:
        if engine is not None:
            if not engine.proposer.close(): log('KinGPT worker still draining at shutdown')
        chain.close()
        if verifier: verifier.close()
if __name__=='__main__': main()
