#!/usr/bin/env python3
"""Optional bounded paired-color UCI match, equal requested time per move."""
import argparse,json,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from KinGPT_backend import ROOT,ASSETS,sha256
from KinGPT_play import VERSION, PROPOSAL_METHOD
from RAG_common import positive
from RAG_audit import write_report
from RAG_retriever import engine_path
from KinGPT_bench import latency
OPENINGS=[['e2e4','e7e5','g1f3','b8c6'],['d2d4','d7d5','c2c4','e7e6'],['e2e4','c7c5','g1f3','d7d6'],['c2c4','e7e5','b1c3','g8f6']]

def main():
    p=argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    p.add_argument('--engine',required=True); p.add_argument('--assets',type=Path,default=ASSETS); p.add_argument('--weights'); p.add_argument('--device',default='xpu'); p.add_argument('--batch',type=positive,default=8); p.add_argument('--depth',type=positive,default=8); p.add_argument('--k',type=positive,default=5); p.add_argument('--llm-k',type=positive,default=5); p.add_argument('--movetime',type=positive,default=250); p.add_argument('--pairs',type=positive,default=4); p.add_argument('--max-plies',type=positive,default=160); p.add_argument('--out',type=Path,default=ROOT/'data'/'KinGPT_augment_match.json'); p.add_argument('--reserve-ms',type=positive,default=15); p.add_argument('--retrieve-fraction',type=float,default=.4); p.add_argument('--threads',type=positive,default=1); p.add_argument('--hash-mb',type=positive,default=16); a=p.parse_args()
    if a.pairs>len(OPENINGS) or a.k>16 or a.llm_k>16 or not 0<a.retrieve_fraction<1: p.error('invalid pairs/k/retrieve fraction')
    import chess,chess.engine
    sf_path=engine_path(a.engine); selected='augment'
    cmd=[sys.executable,'-u',str(ROOT/'src'/'KinGPT_play.py'),'--assets',str(a.assets),'--engine',sf_path,'--device',a.device,'--batch',str(a.batch),'--depth',str(a.depth),'--k',str(a.k),'--llm-k',str(a.llm_k),'--timeout',str(a.movetime),'--reserve-ms',str(a.reserve_ms),'--retrieve-fraction',str(a.retrieve_fraction),'--verify-threads',str(a.threads),'--verify-hash',str(a.hash_mb)]
    if a.weights: cmd+=['--weights',a.weights]
    a.out.parent.mkdir(parents=True,exist_ok=True); report=dict(version=VERSION,policy=selected,proposal_method=PROPOSAL_METHOD,engine_sha256=sha256(sf_path),settings={k:str(v) if isinstance(v,Path) else v for k,v in vars(a).items()},complete=False,games=[])
    try:
        with chess.engine.SimpleEngine.popen_uci(cmd,timeout=60) as hybrid, chess.engine.SimpleEngine.popen_uci(sf_path,timeout=60) as baseline:
            baseline.configure({'Threads':a.threads,'Hash':a.hash_mb})
            for i,opening in enumerate(OPENINGS[:a.pairs],1):
                for white in (True,False):
                    b=chess.Board()
                    for m in opening: b.push_uci(m)
                    game=object(); moves=[]; times={'hybrid':[],'stockfish':[]}; reason=None; outcome=None
                    for _ in range(a.max_plies):
                        outcome=b.outcome(claim_draw=True)
                        if outcome: break
                        name='hybrid' if b.turn==white else 'stockfish'; engine=hybrid if name=='hybrid' else baseline
                        start=time.perf_counter(); result=engine.play(b,chess.engine.Limit(time=a.movetime/1000),game=game); elapsed=(time.perf_counter()-start)*1000
                        if result.move not in b.legal_moves: raise RuntimeError(f'{name} returned illegal move')
                        times[name].append(elapsed); moves.append(dict(move=result.move.uci(),engine=name,wall_ms=elapsed)); b.push(result.move)
                    outcome=b.outcome(claim_draw=True); winner=None if outcome is None or outcome.winner is None else 'hybrid' if outcome.winner==white else 'stockfish'
                    status='censored' if outcome is None else 'draw' if winner is None else 'win' if winner=='hybrid' else 'loss'
                    row=dict(pair=i,hybrid_white=white,opening=opening,status=status,termination=outcome.termination.name if outcome else 'PLY_LIMIT_NOT_DRAW',moves=moves,latencies={k:latency(v) for k,v in times.items()},final_fen=b.fen()); report['games'].append(row); print(f'Game {len(report["games"])}/{2*a.pairs} {status} {len(moves)} plies',flush=True); write_report(a.out,report)
        report['summary']={s:sum(g['status']==s for g in report['games']) for s in ('win','loss','draw','censored')}; report['complete']=True
    except (Exception,KeyboardInterrupt) as e: report['error']=str(e) or type(e).__name__; raise
    finally: write_report(a.out,report); print('Report: '+str(a.out))
if __name__=='__main__': main()
