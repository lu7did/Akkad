#!/usr/bin/env python3
"""Audit trained MiniMind-RAG through its actual UCI process (v0.1.16)."""
import argparse
import json
import math
import statistics
import sys
import time
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'src'))
from RAG_common import Progress, positive, fen_key
from RAG_retriever import parse_board, StockfishRetriever
VERSION='0.1.16'


def arguments(p):
    p.add_argument('--weights',required=True)
    p.add_argument('--engine',required=True,help='Stockfish executable passed to RAG_play')
    p.add_argument('--configure')
    p.add_argument('--tokenizer',default=str(ROOT/'assets/rag_tokenizer'))
    p.add_argument('--device',default='auto')
    p.add_argument('--depth',type=positive,default=8)
    p.add_argument('--timeout',type=positive,default=1000,help='Provider/game budget in ms')
    p.add_argument('--movetime',type=positive,help='UCI budget in ms; defaults to --timeout')
    p.add_argument('--uci-timeout',type=positive,default=60,help='Additional UCI communication tolerance in seconds')
    p.add_argument('--k',type=positive)
    p.add_argument('--python',default=sys.executable)
    p.add_argument('--play',default=str(ROOT/'src/RAG_play.py'))
    p.add_argument('--out',help='JSON report filename under data/')
    p.add_argument('--version',action='version',version=VERSION)


def command(a):
    argv=[a.python,'-u',str(Path(a.play).resolve()),'--weights',str(Path(a.weights).resolve()),'--engine',a.engine,
          '--tokenizer',str(Path(a.tokenizer).resolve()),'--device',a.device,'--depth',str(a.depth),'--timeout',str(a.timeout)]
    if a.configure: argv+=['--configure',str(Path(a.configure).resolve())]
    if a.k is not None: argv+=['--k',str(a.k)]
    return argv


def output_path(a, prefix):
    data=ROOT/'data'; data.mkdir(parents=True,exist_ok=True)
    path=Path(a.out) if a.out else Path(f'{prefix}_{time.time_ns()}.json')
    path=(data/path).resolve() if not path.is_absolute() else path.resolve()
    if not path.is_relative_to(data.resolve()) or path.suffix.lower()!='.json':
        raise ValueError('--out must be a .json path inside miniMind/data')
    return path


def write_report(path, report):
    tmp=path.with_suffix('.json.tmp')
    tmp.write_text(json.dumps(report,ensure_ascii=False,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    tmp.replace(path)


def open_engine(a):
    import chess.engine
    return chess.engine.SimpleEngine.popen_uci(command(a),timeout=a.uci_timeout)


def play_position(engine, board, a):
    import chess.engine
    start=time.monotonic()
    result=engine.play(board,chess.engine.Limit(time=(a.movetime or a.timeout)/1000,depth=a.depth),game=object(),info=chess.engine.INFO_ALL)
    elapsed=(time.monotonic()-start)*1000
    info=result.info; move=result.move
    score=info.get('score'); pov=score.pov(board.turn) if score is not None else None
    return dict(move=move.uci() if move is not None else None,legal=move in board.legal_moves if move is not None else False,
                wall_ms=elapsed,depth=info.get('depth'),nodes=info.get('nodes'),nps=info.get('nps'),
                provider_cp=pov.score() if pov is not None else None,provider_mate=pov.mate() if pov is not None else None)


def exact_score(row):
    if not row or row.get('lowerbound') or row.get('upperbound'): return None
    cp,mate=row.get('cp'),row.get('mate')
    if isinstance(cp,(int,float)) and not isinstance(cp,bool) and math.isfinite(cp) and mate is None: return ('cp',cp)
    if isinstance(mate,int) and not isinstance(mate,bool) and cp is None and mate!=0: return ('mate',mate)
    return None


def compare(best, played):
    b,p=exact_score(best),exact_score(played)
    result=dict(cp_loss=None,cp_delta=None,mate_outcome=None)
    if b is None or p is None: return result
    if b[0]==p[0]=='cp':
        delta=b[1]-p[1]; result.update(cp_delta=delta,cp_loss=max(0,delta))
    else:
        def category(s): return 'winning_mate' if s[0]=='mate' and s[1]>0 else 'losing_mate' if s[0]=='mate' else 'cp'
        result['mate_outcome']=category(b)+'->'+category(p)
    return result


def teacher_comparison(row, board, played, reference=None):
    import chess
    t=row.get('teacher') or {}
    if t.get('perspective')!='side_to_move' or t.get('turn')!=('w' if board.turn else 'b'):
        raise ValueError('missing/incompatible teacher perspective')
    best=t.get('best_move')
    if not best or chess.Move.from_uci(best) not in board.legal_moves: raise ValueError('invalid teacher best_move')
    scores={x['move']:x for x in t.get('candidates',[])}
    b,p=scores.get(best),scores.get(played)
    source='dataset'
    if (exact_score(b) is None or exact_score(p) is None) and reference is not None and played:
        roots=list(dict.fromkeys([chess.Move.from_uci(best),chess.Move.from_uci(played)]))
        values={x['move']:x for x in reference.analyse(board,len(roots),roots)}
        b,p=values.get(best),values.get(played); source='paired_reanalysis'
    result=compare(b,p)
    return dict(expected=best,hit=played==best,teacher_rank=scores.get(played,{}).get('rank'),score_source=source,
                teacher_best_score=b,teacher_played_score=p,**result)


def stats(rows):
    valid=[r for r in rows if r.get('legal')]; measured=[r for r in rows if r.get('wall_ms') is not None]
    losses=[r['cp_loss'] for r in valid if r.get('cp_loss') is not None]
    times=sorted(r['wall_ms'] for r in measured)
    nodes=[r for r in measured if r.get('nodes') is not None]
    comparable=[r for r in valid if 'hit' in r]
    hits=sum(bool(r['hit']) for r in comparable)
    return dict(positions=len(rows),legal=len(valid),illegal=sum(r.get('legal') is False and not r.get('error') for r in rows),
        errors=sum(bool(r.get('error')) for r in rows),hits=hits,hit_denominator=len(comparable),
        accuracy=hits/len(comparable) if comparable else None,overall_hit_rate=hits/len(rows) if rows else None,cp_count=len(losses),mean_cp_loss=statistics.mean(losses) if losses else None,
        median_cp_loss=statistics.median(losses) if losses else None,negative_cp_delta=sum(r.get('cp_delta',0)<0 for r in valid if r.get('cp_delta') is not None),
        mate_outcomes=dict(Counter(r['mate_outcome'] for r in valid if r.get('mate_outcome'))),
        mean_wall_ms=statistics.mean(times) if times else None,median_wall_ms=statistics.median(times) if times else None,
        p95_wall_ms=times[math.ceil(.95*len(times))-1] if times else None,max_wall_ms=max(times) if times else None,
        node_coverage=len(nodes),provider_nodes=sum(r['nodes'] for r in nodes),
        provider_nodes_per_wall_second=sum(r['nodes'] for r in nodes)*1000/sum(r['wall_ms'] for r in nodes) if nodes and sum(r['wall_ms'] for r in nodes)>0 else None)


def main():
    p=argparse.ArgumentParser(description=__doc__); arguments(p)
    p.add_argument('--Audit','--audit',dest='audit',required=True)
    p.add_argument('--reference-engine',help='Optional independent Stockfish for paired reanalysis of missing scores')
    p.add_argument('--reference-depth',type=positive,default=18)
    p.add_argument('--reference-timeout',type=positive,default=20000)
    a=p.parse_args(); rows=[]; engine=reference=None; complete=False; failure=None
    path=output_path(a,'RAG_audit'); start=time.monotonic()
    try:
        with open(a.audit,encoding='utf-8-sig') as f: total=sum(bool(s.strip()) for s in f)
        if not total: raise ValueError('empty audit dataset')
        progress=Progress('Audit',total); engine=open_engine(a)
        if a.reference_engine: reference=StockfishRetriever(a.reference_engine,a.reference_depth,a.reference_timeout)
        with open(a.audit,encoding='utf-8-sig') as f:
            for line_no,line in enumerate(f,1):
                if not line.strip(): continue
                row={'line':line_no}
                try:
                    data=json.loads(line); board=parse_board(data.get('fen') or fen_key(data)); row['fen']=board.fen()
                    row.update(play_position(engine,board,a))
                    if row['legal']:
                        row.update(teacher_comparison(data,board,row['move'],reference))
                    row['stratum']=data.get('stratum')
                except Exception as exc: row['error']=str(exc)
                rows.append(row); progress.update(len(rows),len(rows)==total)
        complete=True
    except (Exception,KeyboardInterrupt) as exc: failure=str(exc) or type(exc).__name__
    finally:
        if reference: reference.close()
        if engine:
            try: engine.quit()
            except Exception: engine.close()
    summary=stats(rows)
    summary['score_sources']={source:stats([r for r in rows if r.get('score_source')==source]) for source in ('dataset','paired_reanalysis')}
    summary['strata']={}
    for field in ('phase','material_state','complexity'):
        groups={}
        for row in rows:
            stratum=row.get('stratum')
            if isinstance(stratum,dict) and field in stratum: groups.setdefault(str(stratum[field]),[]).append(row)
        summary['strata'][field]={key:stats(group) for key,group in groups.items()}
    report=dict(version=VERSION,complete=complete,error=failure,dataset=str(Path(a.audit).resolve()),settings=vars(a),wall_seconds=time.monotonic()-start,summary=summary,positions=rows)
    write_report(path,report); print(json.dumps(summary,indent=2)); print(f'Report: {path}')
    return int(not complete or summary['errors']>0 or summary['illegal']>0)

if __name__=='__main__': sys.exit(main())
