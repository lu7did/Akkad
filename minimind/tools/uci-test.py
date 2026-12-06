#!/usr/bin/env python3
"""Bratko-Kopec UCI benchmark v0.1.8. Requires python-chess.
EPD data: https://gist.github.com/niklasf/73c9565719d124af64ff
"""
import argparse
import json
import sys
import os
from pathlib import Path
import time
from fractions import Fraction
import chess
import chess.engine

EPD = '''1k1r4/pp1b1R2/3q2pp/4p3/2B5/4Q3/PPP2B2/2K5 b - - bm Qd1+;
3r1k2/4npp1/1ppr3p/p6P/P2PPPP1/1NR5/5K2/2R5 w - - bm d5;
2q1rr1k/3bbnnp/p2p1pp1/2pPp3/PpP1P1P1/1P2BNNP/2BQ1PRK/7R b - - bm f5;
rnbqkb1r/p3pppp/1p6/2ppP3/3N4/2P5/PPP1QPPP/R1B1KB1R w KQkq - bm e6;
r1b2rk1/2q1b1pp/p2ppn2/1p6/3QP3/1BN1B3/PPP3PP/R4RK1 w - - bm Nd5 a4;
2r3k1/pppR1pp1/4p3/4P1P1/5P2/1P4K1/P1P5/8 w - - bm g6;
1nk1r1r1/pp2n1pp/4p3/q2pPp1N/b1pP1P2/B1P2R2/2P1B1PP/R2Q2K1 w - - bm Nf6;
4b3/p3kp2/6p1/3pP2p/2pP1P2/4K1P1/P3N2P/8 w - - bm f5;
2kr1bnr/pbpq4/2n1pp2/3p3p/3P1P1B/2N2N1Q/PPP3PP/2KR1B1R w - - bm f5;
3rr1k1/pp3pp1/1qn2np1/8/3p4/PP1R1P2/2P1NQPP/R1B3K1 b - - bm Ne5;
2r1nrk1/p2q1ppp/bp1p4/n1pPp3/P1P1P3/2PBB1N1/4QPPP/R4RK1 w - - bm f4;
r3r1k1/ppqb1ppp/8/4p1NQ/8/2P5/PP3PPP/R3R1K1 b - - bm Bf5;
r2q1rk1/4bppp/p2p4/2pP4/3pP3/3Q4/PP1B1PPP/R3R1K1 w - - bm b4;
rnb2r1k/pp2p2p/2pp2p1/q2P1p2/8/1Pb2NP1/PB2PPBP/R2Q1RK1 w - - bm Qd2 Qe1;
2r3k1/1p2q1pp/2b1pr2/p1pp4/6Q1/1P1PP1R1/P1PN2PP/5RK1 w - - bm Qxg7+;
r1bqkb1r/4npp1/p1p4p/1p1pP1B1/8/1B6/PPPN1PPP/R2Q1RK1 w kq - bm Ne4;
r2q1rk1/1ppnbppp/p2p1nb1/3Pp3/2P1P1P1/2N2N1P/PPB1QP2/R1B2RK1 b - - bm h5;
r1bq1rk1/pp2ppbp/2np2p1/2n5/P3PP2/N1P2N2/1PB3PP/R1B1QRK1 b - - bm Nb3;
3rr3/2pq2pk/p2p1pnp/8/2QBPP2/1P6/P5PP/4RRK1 b - - bm Rxe4;
r4k2/pb2bp1r/1p1qp2p/3pNp2/3P1P2/2N3P1/PPP1Q2P/2KRR3 w - - bm g4;
3rn2k/ppb2rpp/2ppqp2/5N2/2P1P3/1P5Q/PB3PPP/3RR1K1 w - - bm Nh6;
2r2rk1/1bqnbpp1/1p1ppn1p/pP6/N1P1P3/P2B1N1P/1B2QPP1/R2R2K1 b - - bm Bxe4;
r1bqk2r/pp2bppp/2p5/3pP3/P2Q1P2/2N1B3/1PP3PP/R4RK1 b kq - bm f6;
r2qnrnk/p2b2b1/1p1p2pp/2pPpp2/1PP1P3/PRNBB3/3QNPPP/5RK1 w - - bm f4;'''
LEVERS = {2,3,4,6,8,9,11,13,17,20,23,24}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--engine', default=str(Path(__file__).resolve().parents[1] / 'src' / 'minimind.py'), help='Script Python del motor')
    p.add_argument('--weights', required=True)
    p.add_argument('--tokenizer', default=str(Path(__file__).resolve().parents[1] / 'assets' / 'chess_tokenizer'))
    p.add_argument('--device', default='auto')
    p.add_argument('--temperature', type=int, choices=range(201), default=0)
    p.add_argument('--version', action='version', version='0.1.8')
    p.add_argument('--arg', action='append', default=[], help='Argumento del motor, repetir; --arg=--flag')
    p.add_argument('--option', action='append', default=[], help='Opcion UCI Name=Value, repetir')
    p.add_argument('--cwd', help='Directorio de trabajo del motor')
    p.add_argument('--movetime', type=int, default=120000, help='Milisegundos por posicion (default 120000)')
    p.add_argument('--depth', type=int, help='Limite adicional de profundidad')
    p.add_argument('--multipv', type=int, choices=range(1,5), default=1)
    p.add_argument('--timeout', type=float, default=15, help='Tolerancia adicional en segundos')
    p.add_argument('--json', help='Archivo JSON de resultados')
    a = p.parse_args()
    if a.movetime <= 0 or a.timeout <= 0 or (a.depth is not None and a.depth <= 0): p.error('Limites deben ser positivos')
    options = {"Temperature": a.temperature}
    for opt in a.option:
        if '=' not in opt: p.error('--option requiere Name=Value')
        k,v = opt.split('=',1); options[k] = v
    cases = [chess.Board.from_epd(s) for s in EPD.splitlines()]
    assert len(cases)==24
    rows=[]; totals={'T':Fraction(0),'L':Fraction(0)}; hits=0; errors=0
    print("NOTA: politica SFT basada directamente en FEN; cp material, no cabeza de valor neuronal.",flush=True)
    start=time.monotonic()
    try:
        engine=chess.engine.SimpleEngine.popen_uci([sys.executable,"-u",str(Path(a.engine).resolve()),"--weights",str(Path(a.weights).resolve()),"--device",a.device,"--tokenizer",str(Path(a.tokenizer).resolve()),*a.arg],timeout=a.timeout,cwd=a.cwd,env={**os.environ,"PYTHONUTF8":"1","PYTHONIOENCODING":"utf-8"})
        try:
            engine.configure(options)
            if a.multipv>1 and ('MultiPV' not in engine.options or engine.options['MultiPV'].max<a.multipv):
                raise ValueError('El motor no soporta el MultiPV solicitado')
            print(f"Motor: {engine.id.get('name',a.engine)} | {a.movetime} ms | MultiPV={a.multipv}",flush=True)
            for i,(board,ops) in enumerate(cases,1):
                kind='L' if i in LEVERS else 'T'; expected=set(ops['bm']); t=time.monotonic()
                print(f'BK.{i:02d} [{kind}] esperando respuesta...',flush=True)
                limit=chess.engine.Limit(time=a.movetime/1000,depth=a.depth)
                if a.multipv==1:
                    result=engine.play(board,limit,game=object(),info=chess.engine.INFO_ALL)
                    moves=[result.move]; info=result.info
                else:
                    lines=engine.analyse(board,limit,game=object(),multipv=a.multipv)
                    moves=[x['pv'][0] for x in lines if x.get('pv')]; info=lines[0] if lines else {}
                if not moves or any(m not in board.legal_moves for m in moves):
                    raise ValueError(f'BK.{i:02d}: respuesta ausente o ilegal')
                rank=next((j for j,m in enumerate(moves,1) if m in expected),None)
                points=Fraction(1,rank) if rank else Fraction(0); totals[kind]+=points; hits+=int(rank==1)
                elapsed=time.monotonic()-t
                score=info.get('score'); score=score.pov(board.turn) if score is not None else None
                row=dict(id=f'BK.{i:02d}',category=kind,fen=board.fen(),expected=sorted(m.uci() for m in expected),moves=[m.uci() for m in moves],rank=rank,points=float(points),depth=info.get('depth'),nodes=info.get('nodes'),score=str(score) if score is not None else None,wall_ms=round(elapsed*1000))
                rows.append(row)
                print(f"  {'OK' if rank==1 else 'PARCIAL' if rank else 'FALLO'} | motor={', '.join(board.san(m) for m in moves)} | esperado={', '.join(sorted(board.san(m) for m in expected))} | +{points} | depth={row['depth']} nodes={row['nodes']} score={row['score']} | {elapsed:.3f}s",flush=True)
        finally:
            try: engine.quit()
            except (chess.engine.EngineError,TimeoutError,OSError): engine.close()
    except (chess.engine.EngineError,TimeoutError,OSError,ValueError) as exc:
        print(f'ERROR: {exc}',file=sys.stderr); errors=1
    except KeyboardInterrupt:
        print('Interrumpido',file=sys.stderr); errors=1
    total=sum(totals.values()); complete=len(rows)==24
    print(f'\n{"RESULTADO FINAL" if complete else "RESULTADO INCOMPLETO"}: {len(rows)}/24 posiciones')
    print(f'Tacticas: {float(totals["T"]):.3f}/12 | Levers: {float(totals["L"]):.3f}/12')
    print(f'Puntaje: {float(total):.3f}/24 ({float(total)*100/24:.2f}%) | Primera opcion: {hits}/24 | Tiempo: {time.monotonic()-start:.2f}s')
    if a.json:
        Path(a.json).parent.mkdir(parents=True,exist_ok=True)
        with open(a.json,'w',encoding='utf-8') as f: json.dump(dict(context="positional_sft_fen", neural_position_evaluation=False, complete=complete,movetime=a.movetime,depth=a.depth,multipv=a.multipv,score=float(total),tactical=float(totals['T']),lever=float(totals['L']),first_choice=hits,positions=rows),f,indent=2)
    return 1 if errors or not complete else 0

if __name__=='__main__': sys.exit(main())
