"""MiniMind-RAG UCI engine, v0.1.15. stdout is reserved for UCI."""
import argparse, contextlib, hashlib, math, random, sys, threading, time
from pathlib import Path
from RAG_common import ROOT, positive
from RAG_policy import DEFAULT_TOKENIZER, load_tokenizer, model_factory, load_weights, device_for, rank_candidates
from RAG_providers import ProviderChain, load_config, log
from RAG_retriever import emergency_candidates

VERSION='0.1.21'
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
    def __init__(self,args,chain,model,tok,device):
        import chess
        self.a=args; self.chain=chain; self.model=model; self.tok=tok; self.device=device
        self.board=chess.Board(); self.k=args.k or chain.k; self.multipv=1; self.search=None
        self.output_lock=threading.Lock(); self.model_lock=threading.Lock(); self.closing=False
        self.residual=getattr(model,'head',None) is not None and hasattr(model,'backbone')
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
    def run_search(self,job):
        try:
            if not job.fallback:
                with job.lock: job.result=([],'terminal')
                return
            # Reserve a small portion of budget for tokenization/inference.
            deadline=job.deadline-min(.05,job.budget/1000*.15)
            response=self.chain.retrieve(job.board,job.k,deadline,job.stop,job.roots,job.depth,job.data.get('nodes'),job.data.get('mate'))
            rows=response['candidates']; bymove={r['move']:r for r in rows}
            with job.lock:
                if job.done: return
                job.result=([(r,None) for r in rows],response['source']+'_unranked')
            if job.stop.is_set() or not rows: return
            fen=job.board.fen(en_passant='fen')
            if self.residual:
                from RAG_residual import rank_candidates as residual_rank
                with self.model_lock:
                    if job.stop.is_set(): return
                    # Residual trained only with local Stockfish scores; preserve provider order otherwise.
                    if response['source']!='stockfish':
                        log(f'residual bypass source={response["source"]} reason=uncalibrated_provider')
                        return
                    result=residual_rank(self.model,self.tok,fen,rows,self.device)
                ranked=[(m,result['p'][m] if result['applied'] else None) for m in result['order']]
                log(f'residual first={rows[0]["move"]} selected={result["move"]} provider_rank={result["provider_rank"]} '
                    f'changed={int(result["move"]!=rows[0]["move"])} applied={int(result["applied"])} '
                    f'prior={result["prior"][result["move"]]:.6f} delta={result["delta"][result["move"]]:+.6f}')
            else:
                # Preserve the legacy C1..C16 checkpoint behavior.
                moves=sorted(bymove)
                rng=random.Random(int.from_bytes(hashlib.sha256(fen.encode()).digest()[:8],'big')); rng.shuffle(moves)
                with self.model_lock:
                    if job.stop.is_set(): return
                    ranked=rank_candidates(self.model,self.tok,fen,moves,self.device)
            if any(p is not None and not math.isfinite(p) for _,p in ranked): raise ValueError('nonfinite policy')
            with job.lock:
                if not job.done: job.result=([(bymove[m],p) for m,p in ranked],response['source'])
        except Exception as exc: log('search failed: '+str(exc))
        finally:
            with job.lock: job.work_complete=True
            self.finish(job)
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
                    self.send('id name MiniMind-RAG '+VERSION); self.send('id author Akkad')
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

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--weights',required=True); p.add_argument('--engine')
    p.add_argument('--version',action='version',version=VERSION); p.add_argument('--configure',default=None); p.add_argument('--tokenizer',default=str(DEFAULT_TOKENIZER)); p.add_argument('--device',default='auto')
    p.add_argument('--depth',type=positive,default=8); p.add_argument('--timeout',type=positive,default=1000); p.add_argument('--k',type=positive)
    a=p.parse_args()
    if a.k and a.k>16: p.error('--k must be 1..16')
    try:
        config=load_config(a.configure,a.engine,a.depth,a.timeout); chain=ProviderChain(config)
        with contextlib.redirect_stdout(sys.stderr):
            import torch
            from RAG_policy import signature as legacy_signature
            from RAG_residual import OBJECTIVE, load_checkpoint
            device=device_for(a.device); tok=load_tokenizer(a.tokenizer)
            ck=torch.load(a.weights,map_location='cpu',weights_only=True)
            if ck.get('model_signature',{}).get('objective')==OBJECTIVE:
                model,_=load_checkpoint(a.weights,tok,ck)
            else:
                if ck.get('model_signature')!=legacy_signature(tok): raise ValueError('incompatible RAG checkpoint')
                model=model_factory(); model.load_state_dict(ck['model_state_dict'],strict=True)
            del ck
            model.to(device).eval()
            if hasattr(model,'backbone') and hasattr(model,'head'):
                from RAG_residual import rank_candidates as warm_rank
                import chess
                board=chess.Board()
                warm=[dict(move=m,rank=i,cp=0,mate=None) for i,m in enumerate(('e2e4','d2d4','g1f3','c2c4','b1c3'),1)]
                started=time.monotonic(); warm_rank(model,tok,board.fen(),warm,device)
                log(f'residual warmup_ms={round((time.monotonic()-started)*1000)}')
        log(f'MiniMind-RAG {VERSION} weights={Path(a.weights).resolve()} device={device} providers={[s["type"] for s in config["providers"]]}')
        UCI(a,chain,model,tok,device).loop()
    except Exception as exc: log(str(exc)); return 1
    return 0
if __name__=='__main__': sys.exit(main())
