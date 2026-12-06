import argparse,math,time
from pathlib import Path
import chess,chess.engine,chess.pgn
import torch
from common import device_for,Progress
from chess_sft import VERSION,DEFAULT_TOKENIZER,load_tokenizer,model_factory,load_weights,rank_legal,board_from_expanded
from train_sft import index_split,Indexed,evaluate_sample

@torch.inference_mode()
def select(model,tok,board,device,temp):
    ranked,_=rank_legal(model,tok,board,list(board.legal_moves),device)
    if temp==0: return ranked[0][0]
    values=torch.tensor([max(p,1e-300) for _,p in ranked],dtype=torch.float64).log()
    return ranked[int(torch.multinomial(torch.softmax(values/temp,dim=0),1))][0]

def audit_positions(engine,model,tok,device,a):
    import random
    _,offsets,_=index_split(a.src,a.validation,a.seed,a.subset,a.subset_seed)
    ds=Indexed(a.src,offsets,tok)
    try:
        metrics=evaluate_sample(model,tok,ds,device,a.sample,a.seed)
        print('VALID SAMPLE | '+ ' '.join(f'{k}={v:.2%}' if k!='n' else f'n={v}' for k,v in metrics.items()))
        if 'UCI_LimitStrength' in engine.options: engine.configure({'UCI_LimitStrength':False})
        if 'Skill Level' in engine.options: engine.configure({'Skill Level':engine.options['Skill Level'].max})
        n=min(a.sample,len(ds)); loss=0; count=mates=0; bar=Progress('CP AUDIT',n)
        for j,i in enumerate(random.Random(a.seed).sample(range(len(ds)),n),1):
            fen,_=ds.record(i); board=board_from_expanded(fen)
            move=select(model,tok,board,device,0)
            limit=chess.engine.Limit(depth=a.cp_depth)
            best=engine.analyse(board,limit,game=object())['score'].pov(board.turn)
            forced=engine.analyse(board,limit,root_moves=[move],game=object())['score'].pov(board.turn)
            if best.is_mate() or forced.is_mate(): mates+=1
            else: loss+=max(0,best.score()-forced.score()); count+=1
            bar.show(j,f'cp_loss={loss/count:.2f}' if count else 'cp_loss=N/A')
        print(f'CP LOSS | depth={a.cp_depth} | mean={loss/count:.2f} cp | n={count} | mates excluded={mates}' if count else f'CP LOSS | N/A | mates excluded={mates}')
    finally: ds.close()

def main():
    p=argparse.ArgumentParser(); p.add_argument('--weights',required=True); p.add_argument('--tokenizer',default=str(DEFAULT_TOKENIZER)); p.add_argument('--in',dest='src'); p.add_argument('--sample',type=int,default=128); p.add_argument('--subset',type=int,default=100000,help='same random subset limit as train_sft.py'); p.add_argument('--subset-seed',type=int,default=None,help='same sampling seed as train_sft.py'); p.add_argument('--validation',type=float,default=20); p.add_argument('--cp-depth',type=int,default=12); p.add_argument('--engine',required=True); p.add_argument('--games',type=int,default=20); p.add_argument('--elo',type=int,default=1350); p.add_argument('--movetime',type=int,default=50); p.add_argument('--temperature',type=float,default=.2); p.add_argument('--out',default='audit.pgn'); p.add_argument('--device',default='auto'); p.add_argument('--seed',type=int,default=42); p.add_argument('--version',action='version',version=VERSION); a=p.parse_args()
    if a.games<2 or a.movetime<1 or not math.isfinite(a.temperature) or a.temperature<0 or a.sample<0 or a.subset<1 or a.cp_depth<1 or not 0<a.validation<100: p.error('Invalid games/movetime/temperature')
    torch.manual_seed(a.seed); device=device_for(a.device); tok=load_tokenizer(a.tokenizer); model=model_factory(); load_weights(model,a.weights,tok); model.to(device).eval(); w=d=l=0; start=time.monotonic(); bar=Progress('AUDIT',a.games); engine=chess.engine.SimpleEngine.popen_uci(a.engine)
    try:
        if a.src and a.sample: audit_positions(engine,model,tok,device,a)
        option=engine.options.get('UCI_Elo')
        if option is None or not option.min<=a.elo<=option.max: raise ValueError(f'UCI_Elo unsupported or outside engine range: {a.elo}')
        engine.configure({'UCI_LimitStrength':True,'UCI_Elo':a.elo}); dest=Path(a.out); dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('w',encoding='utf-8') as out:
            for i in range(a.games):
                white=i%2==0; board=chess.Board(); game=chess.pgn.Game(); game.headers.update({'Event':'MiniMind vs Stockfish','White':'MiniMind' if white else 'Stockfish','Black':'Stockfish' if white else 'MiniMind'}); node=game; identity=object()
                while not board.is_game_over(claim_draw=True):
                    move=select(model,tok,board,device,a.temperature) if board.turn==white else engine.play(board,chess.engine.Limit(time=a.movetime/1000),game=identity).move
                    if move not in board.legal_moves: raise RuntimeError('Illegal or missing move')
                    board.push(move); node=node.add_variation(move)
                result=board.result(claim_draw=True); game.headers['Result']=result; print(game,file=out,end='\n\n'); out.flush()
                if result=='1/2-1/2': d+=1
                elif (result=='1-0')==white: w+=1
                else: l+=1
                bar.show(i+1,f'W/D/L={w}/{d}/{l} score={(w+.5*d)/(i+1):.2%}',True)
    finally: engine.quit()
    score=(w+.5*d)/a.games; elo=(a.elo+400*math.log10(score/(1-score))) if 0<score<1 else None
    print(f'Games={a.games} W={w} D={d} L={l} score={score:.2%} time={time.monotonic()-start:.2f}s')
    print(f'Elo estimate relative to configured SF {a.elo}: {elo:.0f}' if elo is not None else 'Elo estimate undefined at 0% or 100% score')
if __name__=='__main__': main()
