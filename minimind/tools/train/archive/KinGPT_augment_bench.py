#!/usr/bin/env python3
"""KinGPT-RAG v0.1.23: offline coverage, efficient legal proposals, fixed-time verification, UCI.
No training, no new Teacher evaluations. Requires successful v0.1.22 run.
"""
import argparse, hashlib, json, math, random, statistics, sys, time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from KinGPT_backend import KinGPT, ASSETS, ROOT, sha256
from KinGPT_augment import VERSION, Proposer, LocalSearch, run_mode, ordered, union
from KinGPT_bench import existing, legal, latency, ci, mean, timed, contracts, sampled_cases
from RAG_common import Progress, positive
from RAG_retriever import engine_path
from RAG_audit import compare, exact_score, write_report

MODES=('retriever','kingpt','sf_verify','llm_verify','augment','augment_sequential','direct')
BAD_MATES={'winning_mate->cp','winning_mate->losing_mate','cp->losing_mate'}

def read_json(path): return json.loads(Path(path).read_text(encoding='utf-8-sig'))
def json_hash(obj): return hashlib.sha256(json.dumps(obj,sort_keys=True).encode()).hexdigest()

def load_inputs(a,model,previous):
    """Use the exact v22 cache identity and actual dataset/teacher score records.
    BK uses prior report roots, not a new retrieval for coverage calculations.
    """
    import chess
    if not previous.get('complete') or previous.get('version')!='0.1.22': raise ValueError('need complete KinGPT_compare.json from v0.1.22')
    if previous['signature']!=model.signature: raise ValueError('model/device/batch signature differs from v0.1.22; preserve original settings')
    if previous['engine_sha256']!=a.engine_sha256: raise ValueError('Stockfish executable differs from v0.1.22')
    for key in ('depth','timeout','k'):
        if previous['settings'][key]!=getattr(a,key): raise ValueError('prior retrieval settings differ: '+key)
    output={}; provenance={}
    for kind in ('validate','audit','bk'):
        old=previous[kind]['positions']
        if kind!='bk':
            records,prov=existing(a,kind)
            oldprov=previous[kind]['provenance']
            for field in ('dataset_sha256','sha256'):
                if prov[field]!=oldprov[field]: raise ValueError(kind+' dataset/retrieval hash changed: '+field)
        else:
            records=[]; prov={'source':'v0.1.22 BK retrieval'}
            for r in old:
                b=chess.Board(r['fen']); records.append(dict(board=b,fen6=r['fen'],moves=r['moves'],retrieval=r['retrieval'],expected=r['expected'],category=r['category'],synthetic=r['synthetic_counters']))
        inputs=[(r['fen6'],r['moves']) for r in records]
        key=json_hash([model.signature,inputs])[:24]; path=ROOT/'data'/f'KinGPT_scores_{kind}_{key}.jsonl'
        if not path.is_file(): raise FileNotFoundError('missing previous score cache: '+str(path))
        with path.open(encoding='utf-8-sig') as f:
            header=json.loads(next(f)); scores=[json.loads(line) for line in f if line.strip()]
        if header!=dict(signature=model.signature,inputs=json_hash(inputs)): raise ValueError('score cache identity mismatch '+kind)
        if not len(records)==len(scores)==len(old) or len({r['fen'] for r in scores})!=len(scores): raise ValueError('incomplete or duplicate prior scores '+kind)
        byfen={r['fen']:r for r in scores}; oldby={r['fen']:r for r in old}
        for r in records:
            fen=r['fen6']; sr=byfen[fen]; pr=oldby[fen]; ll=sr['logp']
            if r['moves']!=pr['moves'] or r['expected']!=pr['expected'] or ll!=pr['logp'] or set(ll)!=set(legal(r['board'])): raise ValueError('prior score/candidate/label mismatch '+fen)
            if not all(math.isfinite(v) for v in ll.values()): raise ValueError('nonfinite cached scores')
            r['logp']=ll; r['cached_ms']=sr['all_legal_ms']
        output[kind]=records; provenance[kind]=dict(**prov,score_cache=str(path),score_sha256=sha256(path),n=len(records),synthetic=sum(r['synthetic'] for r in records))
    return output,provenance

def coverage(records,m):
    rows=[]
    for r in records:
        sf=r['moves']; ll=ordered(r['logp'],m); roots=union(sf,ll); expected=set(r['expected'])
        rows.append(dict(fen=r['fen6'],expected=r['expected'],sf=sf,llm=ll,roots=roots,sf_hit=bool(expected.intersection(sf)),llm_hit=bool(expected.intersection(ll)),union_hit=bool(expected.intersection(roots)),extra=len(roots)-len(sf),category=r.get('category')))
    n=len(rows)
    return dict(n=n,sf_coverage=sum(r['sf_hit'] for r in rows),llm_coverage=sum(r['llm_hit'] for r in rows),union_coverage=sum(r['union_hit'] for r in rows),additional_hits=sum(r['union_hit'] and not r['sf_hit'] for r in rows),mean_extra=mean([r['extra'] for r in rows]),positions=rows)

def probe_methods(proposer,records,a):
    """Predeclared conservative gate: exact top M on every VALIDATE probe and
    at least 10% lower median wall time. No AUDIT tuning. Beam is approximate.
    """
    rng=random.Random(a.seed); sample=rng.sample(records,min(a.probes,len(records))); out=[]
    # Warm both generation paths before the timed sample.
    proposer.propose(sample[0]['board'],method='exact')
    try: proposer.propose(sample[0]['board'],method='beam')
    except Exception as exc: print('Beam warmup: '+str(exc),flush=True)
    for i,r in enumerate(sample):
        old=ordered(r['logp'],a.llm_k); results={}
        for method in (('exact','beam') if i%2==0 else ('beam','exact')):
            start=time.monotonic()
            try: p=proposer.propose(r['board'],method=method); p['wall_ms']=(time.monotonic()-start)*1000; results[method]=p
            except Exception as exc: results[method]=dict(error=str(exc),wall_ms=(time.monotonic()-start)*1000)
        exact=results['exact']; beam=results['beam']
        if 'error' in exact: raise RuntimeError('exact proposal failed: '+exact['error'])
        err=max(abs(exact['logp'][m]-r['logp'][m]) for m in exact['moves'])
        if err>.03: raise ValueError('exact logP differs from prior verified cache '+str(err))
        # Tiny score differences can change the ordering of a near tie; log them.
        exact_set=set(exact['moves']); old_set=set(old)
        if exact_set!=old_set and any(r['logp'][m] < r['logp'][old[-1]]-.03 for m in exact_set-old_set): raise ValueError('exact top-M differs materially from cache')
        beam_set=set(beam.get('moves',[])); common=beam_set.intersection(exact_set)
        score_error=max((abs(beam['logp'][m]-r['logp'][m]) for m in beam_set),default=None)
        if score_error is not None and score_error>.03: raise ValueError('beam logP differs from exact cache '+str(score_error))
        out.append(dict(fen=r['fen6'],exact=exact,beam=beam,prior_top=old,cache_error=err,beam_score_error=score_error,top_set_equal=exact_set==beam_set,top1_equal=exact['moves'][0]==(beam.get('moves') or [None])[0],overlap=len(common)/len(exact_set)))
    et=latency([r['exact']['wall_ms'] for r in out]); bt=latency([r['beam']['wall_ms'] for r in out]); matched=sum(r['top_set_equal'] for r in out)
    chosen='beam' if matched==len(out) and all(r['top1_equal'] for r in out) and bt['median']<=.9*et['median'] else 'exact'
    return dict(n=len(out),selected=chosen,top_sets_equal=matched,top1_equal=sum(r['top1_equal'] for r in out),mean_overlap=mean([r['overlap'] for r in out]),exact_ms=et,beam_ms=bt,positions=out,gate='beam only if all exact top sets and top1 agree, median at least 10% faster; otherwise exact')

def run_live(records,proposer,a,kind,journal,identity):
    """One wall budget for each arm. New local searches use fresh game and
    same explicit Threads/Hash. No deep labels generated. Rotation mitigates ordering effects.
    """
    import chess
    rows=[]; bar=Progress('Live '+kind,len(records)); n_modes=len(MODES)
    journal.parent.mkdir(parents=True,exist_ok=True)
    if journal.exists():
        with journal.open('rb+') as f:
            if json.loads(f.readline())!=identity: raise ValueError('live journal identity mismatch')
            while True:
                at=f.tell(); line=f.readline()
                if not line: break
                if not line.endswith(b'\n'): f.seek(at); f.truncate(); break
                row=json.loads(line); idx=len(rows)
                if idx>=len(records) or row['fen']!=records[idx]['fen6'] or row['expected']!=records[idx]['expected'] or set(row['outcomes'])!=set(MODES): raise ValueError('live journal row mismatch')
                rows.append(row)
    else:
        with journal.open('x',encoding='utf-8') as f: f.write(json.dumps(identity)+'\n')
    if rows: print(f'Resume {kind}: {len(rows)}/{len(records)} completed from {journal.name}',flush=True)
    if len(rows)==len(records): return rows
    with LocalSearch(a.engine,a.threads,a.hash_mb) as sf, journal.open('a',encoding='utf-8') as jf:
        sf.warm(chess.Board()); proposer.propose(chess.Board())
        for i,r in enumerate(records[len(rows):],len(rows)+1):
            board=r['board']; outcomes={}; mode_order=MODES[(i-1)%n_modes:]+MODES[:(i-1)%n_modes]
            for mode in mode_order:
                def retrieve(deadline):
                    remain=max(0,int((deadline-time.monotonic())*1000)-5)
                    return sf.search(board,None,a.k,remain,a.depth),'stockfish'
                def verify(roots,ms): return sf.search(board,roots,1,ms)
                actual='augment' if mode=='augment_sequential' else mode
                res=run_mode(board,actual,proposer,retrieve,verify,a.budget,a.reserve_ms,a.retrieve_fraction,parallel=mode!='augment_sequential',drain=True)
                move=res['move']; res['legal']=move in legal(board); res['hit']=move in r['expected']
                teacher=r.get('scores') or {}; best=teacher.get(r['expected'][0]); played=teacher.get(move)
                res['teacher_comparison']=compare(best,played)
                # Strict same-depth MultiPV comparison only. Never impute unknown actions.
                res['teacher_same_depth']=bool(exact_score(best) and exact_score(played) and best.get('rank') is not None and played.get('rank') is not None and best.get('depth') is not None and best['depth']==played.get('depth'))
                outcomes[mode]=res
            row=dict(fen=r['fen6'],expected=r['expected'],category=r.get('category'),synthetic=r['synthetic'],outcomes=outcomes)
            jf.write(json.dumps(row,allow_nan=False)+'\n'); jf.flush(); rows.append(row); bar.update(i,i==len(records))
            if i%32==0 or i==len(records):
                arows=[x['outcomes']['augment'] for x in rows]; sfrows=[x['outcomes']['sf_verify'] for x in rows]; dr=[x['outcomes']['direct'] for x in rows]
                print(f'\n{kind} {i}/{len(records)} augment={sum(x["hit"] for x in arows)} sf_verify={sum(x["hit"] for x in sfrows)} direct={sum(x["hit"] for x in dr)} verified={sum(x["reason"]=="verified" for x in arows)} fallback={sum(x["fallback"] for x in arows)} ms={statistics.median(x["wall_ms"] for x in arows):.2f}',flush=True)
    return rows

def summarize_live(rows):
    out={}; n=len(rows)
    common_cp=[r for r in rows if all(r['outcomes'][m]['teacher_same_depth'] and r['outcomes'][m]['teacher_comparison']['cp_loss'] is not None for m in MODES)]
    for mode in MODES:
        items=[r['outcomes'][mode] for r in rows]
        sf_diff=[int(r['outcomes'][mode]['hit'])-int(r['outcomes']['sf_verify']['hit']) for r in rows]
        direct_diff=[int(r['outcomes'][mode]['hit'])-int(r['outcomes']['direct']['hit']) for r in rows]
        pairs={}
        for baseline in ('retriever','sf_verify','direct'):
            paired=[]; mates=[]
            for r in rows:
                x,y=(r['outcomes'][m] for m in (mode,baseline)); a,b=x['teacher_comparison'],y['teacher_comparison']
                if x['teacher_same_depth'] and y['teacher_same_depth']:
                    if a['cp_loss'] is not None and b['cp_loss'] is not None: paired.append((a['cp_loss'],b['cp_loss']))
                    mates.append((a['mate_outcome'],b['mate_outcome']))
            d=[x-y for x,y in paired]
            pairs[baseline]=dict(n=len(d),cp=mean([x for x,y in paired]),baseline_cp=mean([y for x,y in paired]),delta=mean(d),ci95=ci(d),severe_delta=sum((x>=200)-(y>=200) for x,y in paired),mate_comparable=len(mates),bad_mates=sum(x in BAD_MATES for x,y in mates),baseline_bad_mates=sum(y in BAD_MATES for x,y in mates))
        extra_selected=[r for r in items if r['reason']=='verified' and r['move'] in r['llm'] and r['move'] not in r['sf']]
        extra_available=[r for r in items if r['sf'] and r['llm']]
        out[mode]=dict(n=n,selected_llm_only=len(extra_selected),llm_only_hits=sum(r['hit'] for r in extra_selected),mean_extra_roots=mean([len(set(r['llm'])-set(r['sf'])) for r in extra_available]),hits=sum(r['hit'] for r in items),legal=sum(r['legal'] for r in items),fallbacks=sum(r.get('fallback',False) for r in items),verified=sum(r['reason']=='verified' for r in items),deadline_misses=sum(r.get('deadline_miss',False) for r in items),mean_roots=mean([len(r['roots']) for r in items]),mean_sf_candidates=mean([len(r['sf']) for r in items]),mean_llm_candidates=mean([len(r['llm']) for r in items]),root_coverage=sum(bool(set(r['expected'])&set(r['outcomes'][mode]['roots'] or r['outcomes'][mode]['sf'] or r['outcomes'][mode]['llm'])) for r in rows),wall_ms=latency([r['wall_ms'] for r in items]),resource_wall_ms=latency([r['wall_ms']+r.get('drain_ms',0) for r in items]),retrieve_ms=latency([r['retrieve_ms'] for r in items]),llm_ms=latency([r['llm_ms'] for r in items]),verify_ms=latency([r['verify_ms'] for r in items]),verification_budget_ms=latency([r.get('verification_budget_ms',0) for r in items]),mean_final_depth=mean([r['rows'][0]['depth'] for r in items if r['rows'] and r['rows'][0].get('depth') is not None]),sf_hit_delta=mean(sf_diff),sf_hit_ci95=ci(sf_diff),sf_rescued=sf_diff.count(1),sf_lost=sf_diff.count(-1),direct_hit_delta=mean(direct_diff),direct_hit_ci95=ci(direct_diff),direct_rescued=direct_diff.count(1),direct_lost=direct_diff.count(-1),paired_cp=pairs,common_cp_n=len(common_cp),common_cp=mean([r['outcomes'][mode]['teacher_comparison']['cp_loss'] for r in common_cp]))
    return out

def uci_test(a,report):
    raise RuntimeError("Historical UCI stage retired in v0.1.26; use the original version in a separate checkout for reproduction, or run_KinGPT_augment_v24.ps1 --mon 2 for the current engine.")

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--stage',choices=('compare','uci'),default='compare'); p.add_argument('--assets',type=Path,default=ASSETS); p.add_argument('--weights'); p.add_argument('--device',default='xpu'); p.add_argument('--batch',type=positive,default=8); p.add_argument('--engine',required=True); p.add_argument('--depth',type=positive,default=8); p.add_argument('--timeout',type=positive,default=10000,help='v22 retrieval-cache identity, NOT live wall budget'); p.add_argument('--k',type=positive,default=5); p.add_argument('--llm-k',type=positive,default=5); p.add_argument('--beam-width',type=positive,default=16); p.add_argument('--seed',type=int,default=42); p.add_argument('--probes',type=positive,default=32); p.add_argument('--audit-n',type=positive,default=256); p.add_argument('--budget',type=positive,default=250); p.add_argument('--reserve-ms',type=positive,default=15); p.add_argument('--retrieve-fraction',type=float,default=.4); p.add_argument('--threads',type=positive,default=1); p.add_argument('--hash-mb',type=positive,default=16); p.add_argument('--validate',default=str(ROOT/'assets'/'rag_validate.jsonl')); p.add_argument('--audit',default=str(ROOT/'assets'/'rag_audit.jsonl')); p.add_argument('--validate-cache'); p.add_argument('--audit-cache'); p.add_argument('--prior',type=Path,default=ROOT/'data'/'KinGPT_compare.json'); p.add_argument('--reference',type=Path,default=ROOT/'data'/'KinGPT_reference.json'); p.add_argument('--out',type=Path,default=ROOT/'data'/'KinGPT_augment.json'); a=p.parse_args()
    if a.k>16 or a.llm_k>16 or a.beam_width<a.llm_k or not 0<a.retrieve_fraction<.65 or a.budget<max(50,3*a.reserve_ms): p.error('invalid budget/candidate parameters')
    a.engine=engine_path(a.engine); a.engine_sha256=sha256(a.engine); a.out.parent.mkdir(parents=True,exist_ok=True)
    if a.stage=='uci':
        report=read_json(a.out)
        for k in ('budget','device','batch','k','llm_k','beam_width','reserve_ms','retrieve_fraction','depth','threads','hash_mb'):
            if report['settings'][k]!=getattr(a,k): raise ValueError('UCI settings differ from benchmark: '+k)
        report['uci']=uci_test(a,report); write_report(a.out,report); print('UCI '+json.dumps({k:v for k,v in report['uci'].items() if k!='positions'})); return
    prior=read_json(a.prior); ref=read_json(a.reference); model=KinGPT(a.assets,a.device,a.batch,a.weights)
    if not ref.get('complete') or not ref.get('reference',{}).get('gate',{}).get('passed') or ref['signature']!=model.signature: raise ValueError('need passed original KinGPT reference with same signature')
    report=dict(version=VERSION,complete=False,signature=model.signature,engine_sha256=a.engine_sha256,settings={k:str(v) if isinstance(v,Path) else v for k,v in vars(a).items()},prior_sha256=sha256(a.prior),reference_sha256=sha256(a.reference),notes=['AUDIT is reused historical regression data, not a fresh holdout.','No new Teacher labels: unknown CP remains null.','All live arms have the same requested wall budget; actual elapsed, deadline misses and background drain are recorded.','Verifier is local Stockfish single PV over the complete root union. No new neural weights.'])
    try:
        records,report['provenance']=load_inputs(a,model,prior); report['coverage']={}
        for kind,rs in records.items():
            c=coverage(rs,a.llm_k); report['coverage'][kind]=c; print('Coverage '+kind+' '+json.dumps({k:v for k,v in c.items() if k!='positions'}),flush=True)
        write_report(a.out,report)
        proposer=Proposer(model,a.llm_k,'exact',a.beam_width); report['method']=probe_methods(proposer,records['validate'],a); proposer.method=report['method']['selected']; print('Proposal '+json.dumps({k:v for k,v in report['method'].items() if k!='positions'}),flush=True); write_report(a.out,report)
        # Fixed seeded subset, independent of outcomes; no parameter tuning on AUDIT.
        sample=random.Random(a.seed).sample(records['audit'],min(a.audit_n,len(records['audit']))); report['live']={}
        for kind,rs in [('audit',sample),('bk',records['bk'])]:
            identity=dict(version=VERSION,signature=model.signature,engine=a.engine_sha256,prior=report['prior_sha256'],method=proposer.method,settings={k:getattr(a,k) for k in ('depth','k','llm_k','beam_width','budget','reserve_ms','retrieve_fraction','threads','hash_mb','seed')},inputs=json_hash([(r['fen6'],r['expected']) for r in rs]),modes=list(MODES))
            journal=ROOT/'data'/f'KinGPT_augment_live_{kind}_{json_hash(identity)[:24]}.jsonl'
            rows=run_live(rs,proposer,a,kind,journal,identity); summary=summarize_live(rows); report['live'][kind]=dict(summary=summary,positions=rows,journal=str(journal),journal_sha256=sha256(journal))
            for mode,m in summary.items(): print(f'{kind:5} {mode:19} hit={m["hits"]}/{m["n"]} legal={m["legal"]} verified={m["verified"]} fallback={m["fallbacks"]} median={m["wall_ms"]["median"]:.2f}ms dSFverify={m["sf_hit_delta"]:+.4f} dDirect={m["direct_hit_delta"]:+.4f}',flush=True)
            write_report(a.out,report)
        s=report['live']['audit']['summary']; x=s['augment']; base=s['direct']; cp=x['paired_cp']['direct']; sfcp=x['paired_cp']['sf_verify']
        # Distinguish the contribution of extra hypotheses from practical value
        # at the same requested latency. Do not interpret missing CP as zero.
        def noninferior(pair,hit_ci):
            return bool(pair['n']>=30 and pair['ci95'] and pair['ci95'][1]<=5 and hit_ci[0]>=-.02 and pair['severe_delta']<=0 and pair['bad_mates']<=pair['baseline_bad_mates'])
        def improves(pair,hit_ci):
            return noninferior(pair,hit_ci) and (hit_ci[0]>0 or pair['ci95'][1]<0)
        integrity=x['legal']==x['n'] and x['verified']/x['n']>=.95
        contribution=integrity and improves(sfcp,x['sf_hit_ci95'])
        budget_ok=x['deadline_misses']<=base['deadline_misses']+max(1,int(.05*x['n']))
        latency_ok=x['resource_wall_ms']['median']<=base['resource_wall_ms']['median']*1.10
        strength=integrity and budget_ok and latency_ok and improves(cp,x['direct_hit_ci95'])
        speed=integrity and budget_ok and noninferior(cp,x['direct_hit_ci95']) and x['resource_wall_ms']['median']<=.90*base['resource_wall_ms']['median']
        checks=dict(all_legal=x['legal']==x['n'],verified_rate=x['verified']/x['n'],deadline_comparable=budget_ok,median_resource_latency_comparable=latency_ok,incremental_llm_strength=contribution,strength_vs_direct=strength,latency_gain_with_noninferior_strength_vs_direct=speed)
        status='AUGMENT_PROMISING_PILOT' if contribution and (strength or speed) else 'NO_DEMONSTRATED_AUGMENT_ADVANTAGE'
        report['decision']=dict(status=status,checks=checks,note='Pilot gate: paired hit CI lower >= -2pp, CP CI upper <= +5cp (>=30 strict pairs), no increase severe/bad mates; strength requires hit CI lower >0 or CP CI upper <0; speed requires >=10% median resource-wall gain. Evidence of LLM contribution against sf_verify and practical value against direct SF needed. Thresholds are engineering choices, not Elo. Intervals approximate; audit reused.')
        report['complete']=True; print('Decision '+json.dumps(report['decision']),flush=True)
    except (Exception,KeyboardInterrupt) as exc: report['error']=str(exc) or type(exc).__name__; raise
    finally: write_report(a.out,report); print('Report: '+str(a.out),flush=True)
if __name__=='__main__': main()
