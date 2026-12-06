#!/usr/bin/env python3
"""Frozen-model reference and paired pilot benchmark. No teacher search or training."""
import argparse, collections, hashlib, json, math, random, re, runpy, statistics, sys, time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from KinGPT_backend import KinGPT, ASSETS, ROOT, VERSION, SAMPLE_BLOBS, git_blob, sha256, parse_response, sync
from KinGPT_policy import choose
from RAG_common import Progress, positive, board_from_key, fen_key
from RAG_retriever import StockfishRetriever, engine_path
from RAG_diagnose import read_rows, read_cache, collect, cache_for
from RAG_audit import compare, exact_score, write_report

POLICIES={'retriever':('retriever',0,0),'kingpt':('kingpt',1,0),'selector':('selector',1,0),**{f'fusion_{v:.2f}':('fusion',v,0) for v in (.25,.5,.75)},**{f'verifier_{v}':('verifier',1,v) for v in (25,50,100)}}
HYBRIDS=[x for x in POLICIES if x not in ('retriever','kingpt')]

def timed(fn,device=None):
    if device: sync(device)
    start=time.perf_counter(); val=fn()
    if device: sync(device)
    return val,(time.perf_counter()-start)*1000

def board_for(key,row):
    import chess
    raw=row.get('fen')
    if not raw and row.get('conversations'): raw=row['conversations'][0]['content']
    fields=raw.split() if raw else []
    b=board_from_key(key)
    if len(fields)==6:
        b.halfmove_clock=int(fields[4]); b.fullmove_number=int(fields[5]); return b,False
    return b,True

def fullfen(b): return b.fen(en_passant='fen')
def legal(b): return sorted(m.uci() for m in b.legal_moves)
def sampled_cases(assets):
    import chess
    out=[]
    for name,blob in SAMPLE_BLOBS.items():
        path=assets/name
        if git_blob(path.read_bytes())!=blob: raise ValueError('puzzle source mismatch '+name)
        for i,block in enumerate(path.read_text(encoding='utf-8').split('<|puzzle-start|>')[1:],1):
            for j,part in enumerate(block.split('<|position-start|>')[1:],1):
                fen=re.search(r'^FEN: (.+)$',part,re.M).group(1).strip(); m=re.search(r'^Best move \(UCI\): (.+)$',part,re.M).group(1).strip(); b=chess.Board(fen)
                if not b.is_valid() or m not in legal(b): raise ValueError('invalid upstream puzzle label')
                out.append((name,i,j,b,m))
    if not out: raise ValueError('empty puzzle sample')
    return out

def contracts(model,cases):
    import chess,torch
    probes=[(b,m) for _,_,_,b,m in cases[:3]]+[(chess.Board(), 'e2e4'),(chess.Board('7k/P7/8/8/8/8/8/7K w - - 0 1'),'a7a8q')]
    device=model.device; rows=[]
    for b,expected in probes:
        fen=fullfen(b); ms=list(dict.fromkeys([expected,*legal(b)[:4]])); actual=model.scores(fen,ms); reverse=model.scores(fen,ms[::-1]); ref={m:model.reference_score(fen,m) for m in ms}
        err=max(abs(actual[m]-ref[m]) for m in ms); perm=max(abs(actual[m]-reverse[m]) for m in ms)
        if err>0.01 or perm>0.01: raise ValueError(f'causal/batch/permutation mismatch {err} {perm}')
        rows.append(dict(fen=fen,moves=ms,scores=actual,reference_error=err,permutation_error=perm))
    if device!='cpu':
        model.model.to('cpu'); model.device='cpu'
        try:
            for r in rows:
                cpu=model.scores(r['fen'],r['moves']); error=max(abs(cpu[m]-r['scores'][m]) for m in cpu); r['cpu_error']=error
                if error>.03: raise ValueError(f'CPU/{device} logP mismatch {error}')
        finally: model.model.to(device); model.device=device
    return rows

def reference(model,a,cases):
    import torch
    torch.manual_seed(a.seed); out=[]; bar=Progress('Original',len(cases))
    for i,(theme,puzzle,idx,b,expected) in enumerate(cases,1):
        fen=fullfen(b); raw,ms=timed(lambda:model.generate(fen),model.device); m=parse_response(raw,b); scores,ms2=timed(lambda:model.scores(fen,legal(b)),model.device); pick=max(scores,key=scores.get)
        out.append(dict(theme=theme,puzzle=puzzle,position=idx,fen=fen,expected=expected,raw=raw,parsed=m,legal=m is not None,exact_hit=m==expected,constrained=pick,constrained_hit=pick==expected,raw_ms=ms,constrained_ms=ms2)); bar.update(i,i==len(cases))
    summary={}
    for theme in sorted(set(r['theme'] for r in out)):
        rs=[r for r in out if r['theme']==theme]; summary[theme]=dict(n=len(rs),raw_legal=sum(r['legal'] for r in rs),raw_exact=sum(r['exact_hit'] for r in rs),constrained_exact=sum(r['constrained_hit'] for r in rs))
    return dict(summary=summary,positions=out,note='Official sample, original 10-token sampling; exact UCI only, no alternate-mate judge, so not the published accuracy metric. Seed and device affect sampling.')

def cache_path(a,dataset,rows,explicit,kind):
    if kind=='validate': return cache_for(dataset,rows,a,explicit)
    if explicit: paths=[Path(explicit)]
    else:
        key=hashlib.sha256(json.dumps([sha256(dataset),a.engine,a.engine_sha256,a.depth,a.timeout,a.k,'audit-shallow-v1']).encode()).hexdigest()[:24]; expected=ROOT/'data'/f'RAG_residual_audit_retrieval_{key}.jsonl'
        paths=[expected] if expected.exists() else sorted((ROOT/'data').glob('RAG_residual_audit_retrieval_*.jsonl'))
    matches=[]
    for path in paths:
        items=read_cache(path)
        if items.keys()==rows.keys(): matches.append((path,items))
    if len(matches)!=1: raise ValueError(f'audit cache absent or ambiguous; specify --audit-cache; no regeneration ({len(matches)} matches)')
    path,items=matches[0]; return items,dict(path=str(path),sha256=sha256(path),provenance='exact_fen_set; verify settings against prior run')

def score_cache(model,records,path):
    # Cache identity includes all prompts, expected moves, model, hardware and batch. JSONL journal, resume only complete rows.
    meta=dict(signature=model.signature,inputs=hashlib.sha256(json.dumps([(r['fen6'],r['moves']) for r in records],sort_keys=True).encode()).hexdigest())
    cached={}; path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        with path.open('rb+') as f:
            header=json.loads(f.readline())
            if header!=meta: raise ValueError('cache identity mismatch '+str(path))
            while True:
                at=f.tell(); line=f.readline()
                if not line: break
                if not line.endswith(b'\n'): f.seek(at); f.truncate(); break
                row=json.loads(line); cached[row['fen']]=row
    else:
        with path.open('x',encoding='utf-8') as f: f.write(json.dumps(meta)+'\n')
    bar=Progress('KinGPT',len(records)); out=[]
    with path.open('a',encoding='utf-8') as f:
        for i,r in enumerate(records,1):
            fen=r['fen6']; b=r['board']; ms=legal(b)
            row=cached.get(fen)
            if row is None:
                scores,elapsed=timed(lambda:model.scores(fen,ms),model.device)
                row=dict(fen=fen,logp=scores,all_legal_ms=elapsed); f.write(json.dumps(row,allow_nan=False)+'\n'); f.flush()
            if set(row['logp'])!=set(ms) or not all(math.isfinite(v) for v in row['logp'].values()): raise ValueError('cached legal set/score mismatch')
            out.append(row); bar.update(i,i==len(records))
    return out

def policies(r,ll,a):
    rows=r['retrieval']; out={}
    for name,(mode,alpha,margin) in POLICIES.items():
        c=[dict(move=m) for m in sorted(ll)] if mode=='kingpt' else rows
        out[name]=choose(c,ll,mode,alpha,margin,a.temperature)['move']
    return out

def ci(values):
    if not values: return None
    m=statistics.mean(values); h=1.96*statistics.stdev(values)/math.sqrt(len(values)) if len(values)>1 else 0
    return [m-h,m+h]
def mean(xs): return statistics.mean(xs) if xs else None
def latency(xs):
    xs=sorted(xs); return dict(n=len(xs),mean=mean(xs),median=statistics.median(xs) if xs else None,p95=xs[max(0,math.ceil(.95*len(xs))-1)] if xs else None)
def summarize(rows):
    summary={}; n=len(rows)
    for name in POLICIES:
        hit=[int(r['picks'][name] in r['expected']) for r in rows]; base=[int(r['picks']['retriever'] in r['expected']) for r in rows]; dif=[x-y for x,y in zip(hit,base)]
        pairs=[(r['cp'][name]['cp_loss'],r['cp']['retriever']['cp_loss']) for r in rows if r.get('cp') and r['cp'][name]['cp_loss'] is not None and r['cp']['retriever']['cp_loss'] is not None]
        fixed=[(r['cp'][name]['cp_loss'],r['cp']['retriever']['cp_loss']) for r in rows if r.get('fixed_cp') and r['cp'][name]['cp_loss'] is not None]
        bad={'winning_mate->cp','winning_mate->losing_mate','cp->losing_mate'}
        mates=[(r['cp'][name]['mate_outcome'],r['cp']['retriever']['mate_outcome']) for r in rows if r.get('cp') and all(r['cp'][k]['cp_loss'] is not None or r['cp'][k]['mate_outcome'] is not None for k in (name,'retriever'))]
        summary[name]=dict(n=n,hits=sum(hit),accuracy=mean(hit),changed=sum(r['picks'][name]!=r['picks']['retriever'] for r in rows),rescued=dif.count(1),lost=dif.count(-1),hit_delta=mean(dif),hit_ci95=ci(dif),paired_cp_n=len(pairs),paired_cp=mean([x for x,y in pairs]),paired_first_cp=mean([y for x,y in pairs]),cp_delta=mean([x-y for x,y in pairs]),cp_ci95=ci([x-y for x,y in pairs]),fixed_cp_n=len(fixed),fixed_cp_delta=mean([x-y for x,y in fixed]),fixed_cp_ci95=ci([x-y for x,y in fixed]),fixed_severe_delta=sum((x>200)-(y>200) for x,y in fixed),mate_comparable_n=len(mates),bad_mates=sum(x in bad for x,y in mates),baseline_bad_mates=sum(y in bad for x,y in mates),oracle_hits=sum(bool(set(r['expected'])&set(r['moves'])) for r in rows))
    return summary

def evaluate(records,scored,a):
    out=[]
    for r,s in zip(records,scored):
        picks=policies(r,s['logp'],a); expected=r['expected']; teacher=r.get('scores'); cp=None; fixed=False
        if teacher is not None:
            best=teacher.get(expected[0]); cp={name:compare(best,teacher.get(m)) for name,m in picks.items()}
            vals=[teacher.get(m) for m in set(r['moves']+[expected[0]])]; fixed=all(exact_score(v) is not None and exact_score(v)[0]=='cp' and v.get('rank') is not None and v.get('depth')==best.get('depth') for v in vals)
        out.append(dict(fen=r['fen6'],synthetic_counters=r['synthetic'],expected=expected,moves=r['moves'],retrieval=r['retrieval'],logp=s['logp'],picks=picks,cp=cp,fixed_cp=fixed,all_legal_ms=s['all_legal_ms'],category=r.get('category'),stratum=r.get('stratum')))
    return out

def select(summary):
    # Fixed same-depth MultiPV CP support for every hybrid; choose only a non-degrading improvement.
    viable=[m for m in HYBRIDS if summary[m]['fixed_cp_n'] and summary[m]['fixed_cp_delta']<0 and summary[m]['fixed_severe_delta']<=0 and summary[m]['bad_mates']<=summary[m]['baseline_bad_mates'] and summary[m]['hit_delta']>=-.02]
    return min(viable,key=lambda m:(summary[m]['fixed_cp_delta'],-summary[m]['hit_delta'],m)) if viable else 'retriever'

def existing(a,kind):
    dataset=Path(getattr(a,kind)); rows=read_rows(dataset); items,provenance=cache_path(a,dataset,rows,getattr(a,kind+'_cache'),kind); normalized,fail=collect(rows,items,a.k,'Check '+kind)
    if fail: raise ValueError(f'{len(fail)} cache contract failures: {fail[:2]}')
    records=[]
    for r in normalized:
        b,syn=board_for(r['fen'],rows[r['fen']]); records.append(dict(**r,board=b,fen6=fullfen(b),synthetic=syn,expected=[r['best']]))
    return records,dict(dataset_sha256=sha256(dataset),**provenance)

def bk_records(a):
    import chess
    spec=runpy.run_path(str(Path(__file__).with_name('RAG_Bratko-Kopec.py'))); rows=[]
    with StockfishRetriever(a.engine,a.depth,a.timeout) as ret:
        for i,line in enumerate(spec['EPD'].splitlines(),1):
            b,ops=chess.Board.from_epd(line); cand=ret.analyse(b,a.k)
            if not cand or any(c['move'] not in legal(b) for c in cand): raise ValueError('invalid BK retrieval')
            rows.append(dict(board=b,fen6=fullfen(b),synthetic=True,expected=[m.uci() for m in ops['bm']],moves=[r['move'] for r in cand],retrieval=cand,category='lever' if i in spec['LEVERS'] else 'tactical'))
    return rows

def live_timing(model,records,a,selected):
    """Fixed depth MultiPV plus equal measured wall budget single-PV stockfish on 32 VALIDATE boards.
    Warm both engines and model. No new deep teacher calls; equal search-time is approximate.
    """
    import chess.engine
    rng=random.Random(a.seed); subset=rng.sample(records,min(a.timing_n,len(records))); rows=[]
    with StockfishRetriever(a.engine,a.depth,a.timeout) as ret, chess.engine.SimpleEngine.popen_uci(a.engine) as sf:
        ret.analyse(subset[0]['board'],a.k); sf.play(subset[0]['board'],chess.engine.Limit(time=.01)); model.scores(subset[0]['fen6'],subset[0]['moves'])
        for r in subset:
            b=r['board']; fen=r['fen6']; cand,rt=timed(lambda:ret.analyse(b,a.k)); moves=[c['move'] for c in cand]
            if not moves: raise ValueError('empty live retrieval')
            # Alternate timing order to reduce systematic warm-cache advantage.
            if len(rows)%2: allscores,at=timed(lambda:model.scores(fen,legal(b)),model.device); ll,it=timed(lambda:model.scores(fen,moves),model.device)
            else: ll,it=timed(lambda:model.scores(fen,moves),model.device); allscores,at=timed(lambda:model.scores(fen,legal(b)),model.device)
            mode,alpha,margin=POLICIES[selected]; pick=choose(cand,ll,mode,alpha,margin,a.temperature)['move']; budget=max(.001,min(a.timeout/1000,(rt+it)/1000)); sfmove,sft=timed(lambda:sf.play(b,chess.engine.Limit(time=budget),game=object()))
            best=r['expected'][0]; rows.append(dict(fen=fen,legal_count=len(allscores),k=len(ll),retrieve_ms=rt,candidate_llm_ms=it,all_legal_llm_ms=at,hybrid_ms=rt+it,requested_sf_ms=1000*budget,sf_wall_ms=sft,first=cand[0]['move'],hybrid=pick,kingpt=max(allscores,key=allscores.get),equal_time_sf=sfmove.move.uci(),teacher=best,subset_score_error=max(abs(ll[m]-allscores[m]) for m in ll)))
    if any(r['subset_score_error']>.01 for r in rows): raise ValueError('live subset score mismatch')
    return dict(n=len(rows),selected=selected,latencies={key:latency([r[key] for r in rows]) for key in ('retrieve_ms','candidate_llm_ms','all_legal_llm_ms','hybrid_ms','sf_wall_ms')},hits={key:sum(r[key]==r['teacher'] for r in rows) for key in ('first','hybrid','kingpt','equal_time_sf')},positions=rows,note='Approximate matched measured wall budget; single-PV time limit and OS overhead differ. Small VALIDATE sample, not Elo.')

def uci_check(a,report,selected):
    raise RuntimeError("Historical UCI stage retired in v0.1.26; use the original version in a separate checkout for reproduction, or run_KinGPT_augment_v24.ps1 --mon 2 for the current engine.")

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--stage',choices=['reference','compare','uci'],required=True); p.add_argument('--assets',type=Path,default=ASSETS); p.add_argument('--weights'); p.add_argument('--device',default='xpu'); p.add_argument('--batch',type=positive,default=8); p.add_argument('--engine'); p.add_argument('--depth',type=positive,default=8); p.add_argument('--timeout',type=positive,default=10000); p.add_argument('--k',type=positive,default=5); p.add_argument('--temperature',type=float,default=100); p.add_argument('--seed',type=int,default=42); p.add_argument('--validate',default=str(ROOT/'assets'/'rag_validate.jsonl')); p.add_argument('--audit',default=str(ROOT/'assets'/'rag_audit.jsonl')); p.add_argument('--validate-cache'); p.add_argument('--audit-cache'); p.add_argument('--timing-n',type=positive,default=32); p.add_argument('--out',type=Path,default=ROOT/'data'/'KinGPT_compare.json'); p.add_argument('--reference-limit',type=int,default=0,help='0 = all official sample positions'); a=p.parse_args()
    if not 1<=a.k<=16 or a.temperature<=0 or a.reference_limit<0: p.error('invalid parameters')
    a.out.parent.mkdir(parents=True,exist_ok=True)
    if a.stage=='uci':
        a.engine=engine_path(a.engine); report=json.loads(a.out.read_text(encoding='utf-8')); assert report['complete'];
        if report['engine_sha256']!=sha256(a.engine): raise ValueError('engine changed since comparison')
        report['uci']={}
        for selected in dict.fromkeys([report['selected'],'fusion_0.50']):
            result=uci_check(a,report,selected); report['uci'][selected]=result; print('UCI '+json.dumps({k:v for k,v in result.items() if k!='positions'}))
        write_report(a.out,report); return
    model=KinGPT(a.assets,a.device,a.batch,a.weights); print(f'KinGPT {VERSION} params={model.params} config={model.config} device={model.device}'); report=dict(version=VERSION,complete=False,signature=model.signature,settings={k:str(v) if isinstance(v,Path) else v for k,v in vars(a).items()})
    try:
        cases=sampled_cases(a.assets); report['contracts']=contracts(model,cases); print('Numerical contracts passed')
        if a.stage=='reference':
            report['reference']=reference(model,a,cases[:a.reference_limit] if a.reference_limit else cases); print(json.dumps(report['reference']['summary']))
            rs=report['reference']['positions']; legal_rate=mean([r['legal'] for r in rs]); exact_rate=mean([r['exact_hit'] for r in rs]); report['reference']['gate']={'legal_rate':legal_rate,'exact_rate':exact_rate,'passed':legal_rate>=.90 and exact_rate>=.50,'full_sample':not a.reference_limit}
            if not report['reference']['gate']['passed']: raise RuntimeError('positive control failed conservative sanity gate (90% legal, 50% exact); do not benchmark hybrids')
        else:
            a.engine=engine_path(a.engine); a.engine_sha256=sha256(a.engine); report['engine_sha256']=a.engine_sha256
            for kind in ('validate','audit','bk'):
                records,prov=existing(a,kind) if kind!='bk' else (bk_records(a),{})
                key=hashlib.sha256(json.dumps([model.signature,[(r['fen6'],r['moves']) for r in records]],sort_keys=True).encode()).hexdigest()[:24]
                scored=score_cache(model,records,ROOT/'data'/f'KinGPT_scores_{kind}_{key}.jsonl'); individual=evaluate(records,scored,a); stats=summarize(individual); report[kind]=dict(provenance=prov,summary=stats,positions=individual)
                if kind=='validate':
                    report['selected']=select(stats)
                    candidate=report['selected'] if report['selected']!='retriever' else min(HYBRIDS,key=lambda m:(stats[m]['fixed_cp_delta'] if stats[m]['fixed_cp_delta'] is not None else float('inf'),m))
                    report['timing']=live_timing(model,records,a,candidate)
                if kind=='bk': report[kind]['tactical']=summarize([r for r in individual if r['category']=='tactical']); report[kind]['lever']=summarize([r for r in individual if r['category']=='lever'])
                for name,m in stats.items(): print(f'{kind} {name:14} hits={m["hits"]}/{m["n"]} changed={m["changed"]} rescued={m["rescued"]} lost={m["lost"]} fixedCP(n={m["fixed_cp_n"]}) delta={m["fixed_cp_delta"]}')
                write_report(a.out,report)
            m=report['audit']['summary'][report['selected']]; c=m['fixed_cp_ci95']; h=m['hit_ci95']; report['decision']='HYBRID_PROMISING' if report['selected']!='retriever' and c and c[1]<0 and h and h[0]>=-.02 and m['fixed_severe_delta']<=0 and m['bad_mates']<=m['baseline_bad_mates'] else 'NO_DEMONSTRATED_STRENGTH_GAIN'; print('Selected on VALIDATE: '+report['selected']+' | '+report['decision'])
        report['complete']=True
    except (Exception,KeyboardInterrupt) as exc: report['error']=str(exc) or type(exc).__name__; raise
    finally: write_report(a.out,report); print('Report: '+str(a.out))
if __name__=='__main__': main()
