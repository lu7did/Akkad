#!/usr/bin/env python3
"""MiniMind UCI v0.1.8: positional SFT policy, not a neural value evaluator."""
import argparse
import contextlib
import sys
import threading
import time
from pathlib import Path

VERSION = '0.1.8'
# Keep stdout reserved for protocol even during third-party imports.
UCI_OUT = sys.stdout
for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, 'reconfigure'):
        stream.reconfigure(encoding='utf-8', errors='replace')
with contextlib.redirect_stdout(sys.stderr):
    import chess
    import torch
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools' / 'train'))
    from common import device_for
    from chess_sft import DEFAULT_TOKENIZER, load_tokenizer, model_factory, load_weights, rank_legal

OUT_LOCK = threading.Lock()
def send(msg):
    with OUT_LOCK:
        print(msg, file=UCI_OUT, flush=True)
def log(msg):
    print(f'[MiniMind {VERSION}] {msg}', file=sys.stderr, flush=True)

def material(board, side):
    values = {chess.PAWN:100, chess.KNIGHT:320, chess.BISHOP:330,
              chess.ROOK:500, chess.QUEEN:900}
    return sum(v*(len(board.pieces(p,side))-len(board.pieces(p,not side))) for p,v in values.items())

def score_after(board, move):
    b = board.copy(stack=True)
    b.push(move)
    if b.is_checkmate():
        return 'mate 1'
    if b.is_game_over():
        return 'cp 0'
    return f'cp {material(b,board.turn)}'

class Engine:
    def __init__(self,args):
        self.weights = Path(args.weights).resolve()
        self.device = device_for(args.device)
        self.tok = load_tokenizer(args.tokenizer)
        self.model = None
        self.board = chess.Board()
        self.temperature = args.temperature
        self.topk = 0
        self.multipv = 1
        self.debug = False
        self.thread = None
        self.release = threading.Event()
        self.shutdown = threading.Event()
        self.seed = args.seed
        torch.manual_seed(self.seed)

    def load(self):
        if self.model is not None:
            return
        if not self.weights.is_file():
            raise FileNotFoundError(self.weights)
        t = time.monotonic()
        # No library output may contaminate UCI stdout.
        with contextlib.redirect_stdout(sys.stderr):
            model = model_factory()
            load_weights(model,self.weights,self.tok)
            model.to(self.device).eval()
        self.model = model
        log(f'weights={self.weights} device={self.device} vocab={len(self.tok)} load={time.monotonic()-t:.3f}s')

    def stop(self, wait=False):
        self.release.set()
        if wait and self.thread is not None:
            self.thread.join()
            self.thread = None

    def position(self, args):
        if not args:
            raise ValueError('position requires startpos or fen')
        if args[0]=='startpos':
            b=chess.Board(); i=1
        elif args[0]=='fen' and len(args)>=7:
            b=chess.Board(' '.join(args[1:7])); i=7
        else:
            raise ValueError('invalid position command')
        if not b.is_valid():
            raise ValueError('invalid chess position')
        if len(args)>i:
            if args[i]!='moves': raise ValueError('expected moves')
            for m in args[i+1:]:
                mv=b.parse_uci(m)
                if not mv or mv not in b.legal_moves: raise ValueError(f'illegal move {m}')
                b.push(mv)
        self.board=b

    def option(self, args):
        if not args or args[0]!='name' or 'value' not in args:
            raise ValueError('expected setoption name ... value ...')
        i=args.index('value'); name=' '.join(args[1:i]).lower(); value=' '.join(args[i+1:])
        ranges={'temperature':(0,200),'topk':(0,256),'multipv':(1,256)}
        if name in ranges:
            v=int(value); lo,hi=ranges[name]
            if not lo<=v<=hi: raise ValueError(f'{name} outside {lo}..{hi}')
            setattr(self,name,v)
        elif name=='weightspath':
            path=Path(value).resolve()
            if not path.is_file(): raise FileNotFoundError(path)
            oldpath,oldmodel=self.weights,self.model
            self.weights,self.model=path,None
            try: self.load()
            except Exception:
                self.weights,self.model=oldpath,oldmodel
                raise
        else: log(f'Unknown option {name}')

    @torch.inference_mode()
    def policy(self,board,moves):
        ranked,nodes=rank_legal(self.model,self.tok,board,moves,self.device)
        if self.temperature>0 and self.multipv==1:
            candidates=ranked[:self.topk] if self.topk else ranked
            values=torch.tensor([max(p,1e-300) for _,p in candidates],dtype=torch.float64).log()
            chosen=int(torch.multinomial(torch.softmax(values/(self.temperature/100),dim=0),1).item())
            selected=candidates[chosen]
            ranked=[selected]+[item for item in ranked if item[0]!=selected[0]]
        return ranked,nodes

    def go(self,args):
        self.stop(wait=True)
        self.load()
        b=self.board.copy(stack=True)
        allowed=list(b.legal_moves)
        flags=set(); limits={}; i=0
        keys={'wtime','btime','winc','binc','movestogo','depth','nodes','mate','movetime'}
        while i<len(args):
            k=args[i]; i+=1
            if k in keys:
                if i>=len(args): raise ValueError(f'missing value for {k}')
                v=int(args[i]); i+=1
                if v<0: raise ValueError(f'negative {k}')
                limits[k]=v
            elif k in ('infinite','ponder'): flags.add(k)
            elif k=='searchmoves':
                requested=[]
                while i<len(args) and args[i] not in keys|{'infinite','ponder','searchmoves'}:
                    m=b.parse_uci(args[i]); i+=1
                    if m not in allowed: raise ValueError('illegal searchmoves entry')
                    if m not in requested: requested.append(m)
                allowed=requested
            else: log(f'Unknown go argument {k}')
        self.release.clear(); self.shutdown.clear()
        def worker():
            t=time.monotonic(); best='0000'
            try:
                if allowed and not b.is_game_over():
                    ranked,nodes=self.policy(b,allowed)
                    best=ranked[0][0].uci()
                    ms=int((time.monotonic()-t)*1000)
                    for rank,(move,p) in enumerate(ranked[:self.multipv],1):
                        score=score_after(b,move)
                        send(f'info depth 1 multipv {rank} time {ms} nodes {nodes} nps {int(nodes*1000/max(1,ms))} score {score} pv {move.uci()}')
                        log(f'policy rank={rank} move={move.uci()} probability={p:.6f} score_source=material_after_move')
                else:
                    score='mate 0' if b.is_checkmate() else 'cp 0' if b.is_game_over() else f'cp {material(b,b.turn)}'
                    send(f'info depth 0 time 0 nodes 0 score {score}')
                if flags & {'infinite','ponder'}: self.release.wait()
            except Exception as e:
                log(f'inference failed: {e}')
            finally:
                if not self.shutdown.is_set(): send(f'bestmove {best}')
        self.thread=threading.Thread(target=worker,name='uci-inference',daemon=True)
        self.thread.start()

    def evaluate(self):
        # Nonstandard eval command: report current material, no board mutation.
        self.stop(wait=True)
        t=time.monotonic()
        b=self.board
        score='mate 0' if b.is_checkmate() else 'cp 0' if b.is_game_over() else f'cp {material(b,b.turn)}'
        send(f'info depth 0 nodes 0 time {int((time.monotonic()-t)*1000)} score {score}')
        log('eval: current material only, no neural value head')

    def loop(self):
        try:
            for line in sys.stdin:
                a=line.split()
                if not a: continue
                cmd=a.pop(0)
                try:
                    if cmd=='uci':
                        send(f'id name MiniMind {VERSION}')
                        send('id author MiniMind-Chess')
                        send(f'option name Temperature type spin default {self.temperature} min 0 max 200')
                        send('option name TopK type spin default 0 min 0 max 256')
                        send('option name MultiPV type spin default 1 min 1 max 256')
                        send(f'option name WeightsPath type string default {self.weights}')
                        send('uciok')
                    elif cmd=='isready': self.load(); send('readyok')
                    elif cmd=='debug': self.debug=bool(a and a[0]=='on')
                    elif cmd=='register': send('registration ok')
                    elif cmd=='setoption': self.stop(wait=True); self.option(a)
                    elif cmd=='ucinewgame': self.stop(wait=True); self.position(['startpos'])
                    elif cmd=='position': self.stop(wait=True); self.position(a)
                    elif cmd=='go':
                        if a==['eval']:
                            self.evaluate(); send('bestmove 0000')
                        else: self.go(a)
                    elif cmd=='eval': self.evaluate()
                    elif cmd=='stop': self.stop()
                    elif cmd=='ponderhit': self.release.set()
                    elif cmd=='quit': break
                    else: log(f'Unknown command {cmd}')
                except Exception as e:
                    log(f'{cmd}: {e}')
                    if cmd=='isready': return 1
                    if cmd=='go': send('bestmove 0000')
        finally:
            self.shutdown.set(); self.stop(wait=True)
        return 0

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--weights',required=True)
    p.add_argument('--tokenizer',default=str(DEFAULT_TOKENIZER))
    p.add_argument('--device',default='auto')
    p.add_argument('--temperature',type=int,choices=range(201),default=10)
    p.add_argument('--seed',type=int,default=42)
    p.add_argument('--version',action='version',version=VERSION)
    args=p.parse_args()
    if not Path(args.weights).is_file(): p.error(f'weights not found: {args.weights}')
    try:
        engine=Engine(args)
        log('UCI ready; positional SFT policy; cp is material, not neural evaluation')
        return engine.loop()
    except Exception as e:
        log(str(e)); return 1

if __name__=='__main__': sys.exit(main())
