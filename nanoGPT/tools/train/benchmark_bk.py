from kraken_common import *
from bk_cases import EPD, LEVERS

def main():
    p=parser('Compare Chimera and Kraken through actual UCI player on BK24'); p.add_argument('--engine',required=True); p.add_argument('--device',default='xpu'); p.add_argument('--k',default='10'); p.add_argument('--depth',type=int,default=10); p.add_argument('--movetime',type=int,default=15000); p.add_argument('--verify-threads',type=int,default=1); p.add_argument('--verify-hash',type=int,default=16); a=p.parse_args(); ensure_dirs(); plan_=plan(a)
    if min(a.depth,a.movetime,a.verify_threads,a.verify_hash)<1: raise ValueError('Invalid BK options')
    m=require_stage('kraken_validation',plan_); check_meta(m['inputs']['weights']); original_assets()
    import chess, chess.engine
    from augment import parse_k
    parse_k(a.k); cases=[chess.Board.from_epd(s) for s in EPD.splitlines()]; assert len(cases)==24
    results={}; bar=Progress('Bratko-Kopec Chimera vs Kraken',48,'positions'); done=0
    for name in ('chimera','kraken'):
        assets=ROOT/'assets'/name; args=[sys.executable,'-u',str(ROOT/'src/player.py'),'--assets',str(assets),'--engine',str(Path(a.engine).resolve()),'--device',a.device,'--depth',str(a.depth),'--k',a.k,'--timeout',str(a.movetime),'--verify-threads',str(a.verify_threads),'--verify-hash',str(a.verify_hash)]
        rows=[]; start=time.monotonic(); hits=0
        # Same engine setup, clock, and settings; no auxiliary audit search.
        with chess.engine.SimpleEngine.popen_uci(args,timeout=max(120,a.movetime/1000+60)) as eng:
            for i,(board,ops) in enumerate(cases,1):
                t=time.monotonic(); response=eng.play(board,chess.engine.Limit(time=a.movetime/1000,depth=a.depth),game=object(),info=chess.engine.INFO_ALL)
                move=response.move
                if move not in board.legal_moves: raise RuntimeError(f'{name} BK {i}: invalid move')
                ok=move in ops['bm']; hits+=int(ok); done+=1; info=response.info; sc=info.get('score'); score=sc.pov(board.turn) if sc is not None else None
                rows.append(dict(id=i,fen=board.fen(),category='L' if i in LEVERS else 'T',expected=sorted(x.uci() for x in ops['bm']),move=move.uci(),correct=ok,depth=info.get('depth'),nodes=info.get('nodes'),score_cp=score.score() if score is not None else None,mate=score.mate() if score is not None else None,score_pov='side_to_move',wall_ms=round((time.monotonic()-t)*1000,3)))
                bar.update(done,f'{name} BK={i}/24 hits={hits}',force=True)
        results[name]=dict(hits=hits,tactical=sum(x['correct'] for x in rows if x['category']=='T'),lever=sum(x['correct'] for x in rows if x['category']=='L'),seconds=time.monotonic()-start,positions=rows)
        atomic_json(DATA/'kraken_bk_partial.json',results)
    report=dict(complete=True,plan=plan_,k=a.k,depth=a.depth,movetime=a.movetime,threads=a.verify_threads,hash_mb=a.verify_hash,weights=m['inputs']['weights']['sha256'],results=results,delta=results['kraken']['hits']-results['chimera']['hits'],note='BK is small; no automatic promotion or ELO claim')
    atomic_json(DATA/'kraken_bk.json',report); print(f'BK24 Chimera={results["chimera"]["hits"]}/24 Kraken={results["kraken"]["hits"]}/24 delta={report["delta"]:+d}',flush=True)
if __name__=='__main__': main()
