"""Isolated Sargon-Plus adapter: capture the last complete root iteration."""
import argparse, contextlib, json, sys
from pathlib import Path
from RAG_retriever import parse_board

def main():
    p=argparse.ArgumentParser(); p.add_argument('--fen',required=True); p.add_argument('--network',required=True)
    for key,default in [('depth',4),('timeout',1000),('k',5),('qdepth',2)]: p.add_argument('--'+key,type=int,default=default)
    p.add_argument('--root-moves',nargs='+'); a=p.parse_args(); sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'nurse'/'src'))
    from nurse._legacy.players.sargon_plus import SargonPlusPlayer
    from nurse._legacy.evaluators.grumpy import GrumpyEvaluator
    from nurse._legacy.types import MATE_CP
    class Capture(SargonPlusPlayer):
        def _iteration(self,board,legal,depth,root,previous_score=None):
            if a.root_moves: legal=[m for m in legal if m.uci() in a.root_moves]
            return super()._iteration(board,legal,depth,root,previous_score)
        def _after_level_complete(self,board,scored,depth,root):
            super()._after_level_complete(board,scored,depth,root)
            self.completed=(list(scored),depth)
    board=parse_board(a.fen); rows=[]
    if list(board.legal_moves):
        with contextlib.redirect_stdout(sys.stderr):
            ev=GrumpyEvaluator(a.network)
            try:
                player=Capture(ev,depth=a.depth,qdepth=a.qdepth,tmax_ms=a.timeout,seed=42,boost=0,turbo=0)
                choice=player.choose(board); scores,depth=player.completed
            finally: ev.close()
        for i,(score,move) in enumerate(sorted(scores,key=lambda x:(-x[0],x[1].uci()))[:a.k],1):
            # Sargon root scores are STM; its mate sentinel has no distance.
            rows.append(dict(move=move.uci(),rank=i,cp=int(score) if abs(score)<MATE_CP else None,mate=None,mate_outcome=(1 if score>0 else -1) if abs(score)>=MATE_CP else None,depth=depth,nodes=choice.nodes,pv=[move.uci()]))
    print(json.dumps(rows))
if __name__=='__main__': main()
