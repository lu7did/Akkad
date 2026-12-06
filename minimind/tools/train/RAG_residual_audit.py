#!/usr/bin/env python3
"""Paired residual evaluation on existing AUDIT Teacher labels and Bratko-Kopec.
No deep Teacher analysis, no edits to datasets or old caches/checkpoints.
"""
import argparse, hashlib, json, math, sys, time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
import torch
from RAG_common import ROOT, Progress, fen_key
from RAG_policy import load_tokenizer, device_for
from RAG_residual import VERSION, load_checkpoint, prepare, score_value
from RAG_residual_train import common_args, configure, examples, predict_all, metrics, show, permutation_check
from RAG_diagnose import read_rows, read_cache, collect, metadata, retrieve_audit, digest_file
from RAG_audit import write_report
from RAG_retriever import StockfishRetriever


def cached_audit(a,rows):
    data=ROOT/'data'; data.mkdir(parents=True,exist_ok=True)
    key=hashlib.sha256(json.dumps([digest_file(a.audit),a.engine,a.engine_sha256,a.depth,a.timeout,a.k,'audit-shallow-v1']).encode()).hexdigest()[:24]
    path=data/f'RAG_residual_audit_retrieval_{key}.jsonl'
    if path.exists():
        items=read_cache(path); print(f'Audit cache reused: {path}',flush=True)
    else:
        items,fail=retrieve_audit(rows,a)
        if fail: raise ValueError(f'audit retrieval failed: {fail[:3]}')
        tmp=path.with_suffix('.tmp')
        with tmp.open('w',encoding='utf-8',newline='\n') as f:
            for fen,r in items.items(): f.write(json.dumps(dict(fen=fen,**r),allow_nan=False)+'\n')
        tmp.replace(path)
    if items.keys()!=rows.keys(): raise ValueError('audit cache FEN mismatch')
    return items,dict(path=str(path),sha256=digest_file(path))


def bk(model,tok,device,a):
    import chess,runpy
    spec=runpy.run_path(str(Path(__file__).with_name('RAG_Bratko-Kopec.py')))
    cases=[chess.Board.from_epd(s) for s in spec['EPD'].splitlines()]; rows=[]; enc=[]; expected=[]; bar=Progress('BK retrieve',len(cases))
    with StockfishRetriever(a.engine,a.depth,a.timeout) as ret:
        for i,(board,ops) in enumerate(cases,1):
            candidates=ret.analyse(board,a.k); moves=[r['move'] for r in candidates]
            if len(moves)!=min(a.k,board.legal_moves.count()) or len(set(moves))!=len(moves) or any(chess.Move.from_uci(m) not in board.legal_moves for m in moves): raise ValueError('invalid BK candidates')
            fen=fen_key({'fen':board.fen(en_passant='fen')}); rows.append(dict(fen=fen,moves=moves,retrieval=candidates))
            e=prepare(fen,candidates,tok); e['bypass']=any(score_value(c) is None for c in candidates); enc.append(e)
            expected.append(set(m.uci() for m in ops['bm'])); bar.update(i,i==len(cases))
    preds,ms=predict_all(model,rows,enc,device,a.batch,'BK policy'); out=[]
    for i,(r,p,exp) in enumerate(zip(rows,preds,expected),1):
        first=r['moves'][0]; pick=p['move']; out.append(dict(id=i,category='lever' if i in spec['LEVERS'] else 'tactical',fen=r['fen'],expected=sorted(exp),candidates=r['retrieval'],first=first,neural=pick,first_hit=first in exp,neural_hit=pick in exp,oracle_hit=bool(exp.intersection(r['moves'])),random_expected=len(exp.intersection(r['moves']))/len(r['moves']),prediction=p))
        print(f'BK.{i:02} first={first} neural={pick} expected={",".join(sorted(exp))} first_hit={int(first in exp)} neural_hit={int(pick in exp)}')
    def agg(rs): return dict(n=len(rs),first=sum(r['first_hit'] for r in rs),neural=sum(r['neural_hit'] for r in rs),oracle=sum(r['oracle_hit'] for r in rs),random_expected=sum(r['random_expected'] for r in rs))
    return dict(overall=agg(out),tactical=agg([r for r in out if r['category']=='tactical']),lever=agg([r for r in out if r['category']=='lever']),positions=out,policy_batch_ms_per_position=ms,permutation=permutation_check(model,rows,tok,device))


def assessment(m,perm):
    # AUDIT is previously inspected; these are screening criteria, not a release certification.
    cp=m['fixed_same_depth_cp']; hit=m['global_best']['paired_neural_minus_first']; mates=m['paired_mate_outcomes']; severe=m['fixed_severe_cp']
    # Explicitly require meaningful CPL and hit evidence; fixed complete CP subset avoids varying denominator.
    ci=cp['delta']['ci95']; hitci=hit['ci95']
    def bad(name):
        d=mates.get(name,{}); return sum(v for k,v in d.items() if k=='winning_mate->cp' or k=='winning_mate->losing_mate' or k=='cp->losing_mate')
    good=bool(perm['passed'] and cp['n']>0 and ci and ci[1]<0 and hitci and hitci[0]>=-.02 and severe.get('neural',0)<=severe.get('first',0) and bad('neural')<=bad('first'))
    return dict(status='GO_100K_CONTROLLED' if good else 'HOLD_100K',criteria=dict(permutation=perm['passed'],fixed_cp_n=cp['n'],cp_improvement_ci_upper_lt_zero=bool(ci and ci[1]<0),hit_noninferior_ci_lower_ge_minus_2pp=bool(hitci and hitci[0]>=-.02),severe_not_increased=severe.get('neural',0)<=severe.get('first',0),bad_mates_not_increased=bad('neural')<=bad('first')),note='Screening on reused AUDIT; final independent test still required. No automatic deployment.')


def main():
    p=argparse.ArgumentParser(description=__doc__); common_args(p); p.add_argument('--weights',required=True); p.add_argument('--audit'); p.add_argument('--bk',action='store_true'); p.add_argument('--out',required=True); a=p.parse_args()
    if bool(a.audit)==bool(a.bk): p.error('choose exactly one of --audit / --bk')
    path=Path(a.out).resolve(); path.parent.mkdir(parents=True,exist_ok=True); configure(a)
    tok=load_tokenizer(a.tokenizer); device=device_for(a.device); model,ck=load_checkpoint(a.weights,tok); epoch=ck['epoch']; provenance=ck.get('provenance',{}); del ck; model.to(device).eval()
    report=dict(version=VERSION,complete=False,settings=vars(a),weights_sha256=digest_file(a.weights),epoch=epoch)
    try:
        if a.bk:
            report['bk']=bk(model,tok,device,a); print('BK '+json.dumps({k:report['bk'][k] for k in ('overall','tactical','lever','permutation')}))
            if not report['bk']['permutation']['passed']: raise RuntimeError('BK permutation contract failed')
        else:
            if provenance.get('audit_sha256') and digest_file(a.audit)!=provenance['audit_sha256']: raise ValueError('AUDIT changed since training; use original held-out dataset for pilot comparison')
            rows=read_rows(a.audit); items,cache=cached_audit(a,rows); normalized,fail=collect(rows,items,a.k,'Check audit')
            report.update(cache=cache,contract_failures=fail,metadata=metadata(normalized))
            if fail: raise ValueError(f'{len(fail)} audit contract failures: {fail[0]}')
            encoded=examples(normalized,tok); preds,ms=predict_all(model,normalized,encoded,device,a.batch,'Policy audit')
            m,individual=metrics(normalized,preds); perm=permutation_check(model,normalized,tok,device); report.update(metrics=m,positions=individual,policy_batch_ms_per_position=ms,permutation=perm,decision=assessment(m,perm))
            show('AUDIT',m); print('AUDIT decision '+json.dumps(report['decision'])); print('Paired CP '+json.dumps(m['paired_cp'])); print('Fixed same depth CP '+json.dumps(m['fixed_same_depth_cp']))
            if not perm['passed']: raise RuntimeError('audit permutation contract failed')
        report['complete']=True
    except (Exception,KeyboardInterrupt) as exc:
        report['error']=str(exc) or type(exc).__name__; raise
    finally:
        write_report(path,report); print(f'Report: {path}',flush=True)

if __name__=='__main__':
    try: main()
    except KeyboardInterrupt: sys.exit(130)
    except Exception as exc: print('ERROR: '+str(exc),file=sys.stderr); sys.exit(1)
