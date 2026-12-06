#!/usr/bin/env python3
"""KinGPT-RAG v0.1.24: exact KV cache gate, persistent worker, matched v23 replay, UCI.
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
    """Compare all legal joint probabilities, not only selected moves. No audit tuning.
    Gate KV on equivalence and measurable speed, otherwise retain exact.
    """
    import chess
    sample=random.Random(a.seed).sample(records,min(a.probes,len(records)))
    # Include explicit promotion, en passant, castling, and both colors. These
    # contracts do not enter the performance sample.
    special=[chess.Board(fen) for fen in (
        '7k/P7/8/8/8/8/8/7K w - - 0 1',
        '7k/8/8/3pP3/8/8/8/7K w - d6 0 1',
        'r3k2r/8/8/8/8/8/8/R3K2R b KQkq - 0 1',
        'rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1')]
    proposer.propose(sample[0]['board'],method='exact',all_scores=True)
    kv_error=None
    try: proposer.propose(sample[0]['board'],method='kv',all_scores=True)
    except Exception as exc: kv_error=str(exc) or type(exc).__name__
    out=[]
    for i,r in enumerate(sample+[dict(board=b,fen6=b.fen(en_passant='fen')) for b in special]):
        results={}; methods=('exact','kv') if i%2==0 else ('kv','exact')
        for method in methods:
            start=time.monotonic()
            try:
                if method=='kv' and kv_error: raise RuntimeError(kv_error)
                p=proposer.propose(r['board'],method=method,all_scores=True)
                p['wall_ms']=(time.monotonic()-start)*1000; results[method]=p
            except Exception as exc: results[method]=dict(error=str(exc) or type(exc).__name__,wall_ms=(time.monotonic()-start)*1000)
        exact=results['exact']; kv=results['kv']
        if 'error' in exact: raise RuntimeError('exact proposal failed: '+exact['error'])
        ep=exact.pop('all_logp'); kp=kv.pop('all_logp',{})
        old=r.get('logp'); prior_error=max(abs(ep[m]-old[m]) for m in ep) if old is not None and set(ep)==set(old) else None
        if old is not None and (prior_error is None or prior_error>.03): raise ValueError('exact logP differs from prior cache')
        err=max(abs(ep[m]-kp[m]) for m in ep) if set(ep)==set(kp) else None
        out.append(dict(fen=r['fen6'],exact=exact,kv=kv,cache_error=prior_error,kv_score_error=err,all_moves_equal=set(ep)==set(kp),top_set_equal=set(exact['moves'])==set(kv.get('moves',[])),top1_equal=exact['moves'][0]==(kv.get('moves') or [None])[0],special=i>=len(sample),legal_n=len(ep)))
    normal=out[:len(sample)]; et=latency([r['exact']['wall_ms'] for r in normal]); kt=latency([r['kv']['wall_ms'] for r in normal if 'error' not in r['kv']]);
    equivalent=all(r['all_moves_equal'] and r['top_set_equal'] and r['top1_equal'] and r['kv_score_error'] is not None and r['kv_score_error']<=.001 for r in out)
    faster=kt['n']==len(normal) and kt['median']<=.90*et['median']
    chosen='kv' if equivalent and faster else 'exact'
    return dict(n=len(normal),special_n=len(special),selected=chosen,equivalent=equivalent,faster=faster,top_sets_equal=sum(r['top_set_equal'] for r in out),top1_equal=sum(r['top1_equal'] for r in out),max_logp_error=max((r['kv_score_error'] for r in out if r['kv_score_error'] is not None),default=None),exact_ms=et,kv_ms=kt,median_speedup=et['median']/kt['median'] if kt['median'] else None,positions=out,gate='KV only if all legal scores agree <=1e-3, top sets and top1 equal incl. special moves, and median >=10% faster; else exact')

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
        out[mode]=dict(n=n,selected_llm_only=len(extra_selected),llm_only_hits=sum(r['hit'] for r in extra_selected),mean_extra_roots=mean([len(set(r['llm'])-set(r['sf'])) for r in extra_available]),hits=sum(r['hit'] for r in items),legal=sum(r['legal'] for r in items),fallbacks=sum(r.get('fallback',False) for r in items),emergency=sum(r.get('emergency',False) for r in items),llm_degraded=sum(r.get('llm_degraded',False) for r in items),sf_only_verified=sum(r.get('llm_degraded',False) and r['reason']=='verified' for r in items),worker_pending=sum(r.get('llm_worker_pending',False) for r in items),worker_compute_ms=latency([r['worker_compute_ms'] for r in items if r.get('worker_compute_ms') is not None]),worker_queue_ms=latency([r['worker_queue_ms'] for r in items if r.get('worker_queue_ms') is not None]),verified=sum(r['reason']=='verified' for r in items),deadline_misses=sum(r.get('deadline_miss',False) for r in items),mean_roots=mean([len(r['roots']) for r in items]),mean_sf_candidates=mean([len(r['sf']) for r in items]),mean_llm_candidates=mean([len(r['llm']) for r in items]),root_coverage=sum(bool(set(r['expected'])&set(r['outcomes'][mode]['roots'] or r['outcomes'][mode]['sf'] or r['outcomes'][mode]['llm'])) for r in rows),wall_ms=latency([r['wall_ms'] for r in items]),resource_wall_ms=latency([r['wall_ms']+r.get('drain_ms',0) for r in items]),retrieve_ms=latency([r['retrieve_ms'] for r in items]),llm_ms=latency([r['llm_ms'] for r in items]),verify_ms=latency([r['verify_ms'] for r in items]),verification_budget_ms=latency([r.get('verification_budget_ms',0) for r in items]),mean_final_depth=mean([r['rows'][0]['depth'] for r in items if r['rows'] and r['rows'][0].get('depth') is not None]),sf_hit_delta=mean(sf_diff),sf_hit_ci95=ci(sf_diff),sf_rescued=sf_diff.count(1),sf_lost=sf_diff.count(-1),direct_hit_delta=mean(direct_diff),direct_hit_ci95=ci(direct_diff),direct_rescued=direct_diff.count(1),direct_lost=direct_diff.count(-1),paired_cp=pairs,common_cp_n=len(common_cp),common_cp=mean([r['outcomes'][mode]['teacher_comparison']['cp_loss'] for r in common_cp]))
    return out

def historical_delta(rows,old):
    if len(rows)!=len(old) or any((r['fen'],r['expected'])!=(o['fen'],o['expected']) for r,o in zip(rows,old)): raise ValueError('unmatched historical sample')
    result={}
    for mode in MODES:
        pairs=[(r['outcomes'][mode],o['outcomes'][mode]) for r,o in zip(rows,old)]
        hd=[int(x['hit'])-int(y['hit']) for x,y in pairs]
        cp=[x['teacher_comparison']['cp_loss']-y['teacher_comparison']['cp_loss'] for x,y in pairs if x['teacher_same_depth'] and y['teacher_same_depth'] and x['teacher_comparison']['cp_loss'] is not None and y['teacher_comparison']['cp_loss'] is not None]
        result[mode]=dict(n=len(pairs),hits_v23=sum(y['hit'] for x,y in pairs),hits_v24=sum(x['hit'] for x,y in pairs),hit_delta=sum(hd),hit_delta_ci95=ci(hd),rescued=hd.count(1),lost=hd.count(-1),cp_pairs=len(cp),cp_delta=mean(cp),cp_ci95=ci(cp),verified_delta=sum((x['reason']=='verified')-(y['reason']=='verified') for x,y in pairs),fallback_delta=sum(int(x.get('fallback',False))-int(y.get('fallback',False)) for x,y in pairs),legal_delta=sum(int(x['legal'])-int(y['legal']) for x,y in pairs),wall_ms_delta=latency([x['wall_ms']-y['wall_ms'] for x,y in pairs]),verify_budget_delta=latency([x.get('verification_budget_ms',0)-y.get('verification_budget_ms',0) for x,y in pairs]),resource_wall_ms_delta=latency([x['wall_ms']+x.get('drain_ms',0)-y['wall_ms']-y.get('drain_ms',0) for x,y in pairs]))
    return result


def uci_delta(new,old):
    if [(r['fen']) for r in new['positions']] != [(r['fen']) for r in old['positions']]: raise ValueError('UCI historical sample mismatch')
    return dict(n=new['n'],hits_v23=old['hits'],hits_v24=new['hits'],hit_delta=new['hits']-old['hits'],verified_v23=old['verified'],verified_v24=new['verified'],verified_delta=new['verified']-old['verified'],legal_v23=old['legal'],legal_v24=new['legal'],wall_ms_delta=latency([x['wall_ms']-y['wall_ms'] for x,y in zip(new['positions'],old['positions'])]))

def uci_test(a,report):
    import chess,chess.engine
    if not report.get('complete'): raise ValueError('benchmark incomplete')
    if report['engine_sha256']!=sha256(a.engine): raise ValueError('engine changed')
    from KinGPT_play import VERSION as PLAYER_VERSION, PROPOSAL_METHOD
    cmd=[sys.executable,'-u',str(ROOT/'src'/'KinGPT_play.py'),'--assets',str(a.assets),'--engine',a.engine,'--device',a.device,'--depth',str(a.depth),'--timeout',str(a.budget),'--batch',str(a.batch),'--k',str(a.k),'--llm-k',str(a.llm_k),'--reserve-ms',str(a.reserve_ms),'--retrieve-fraction',str(a.retrieve_fraction),'--verify-threads',str(a.threads),'--verify-hash',str(a.hash_mb)]
    if a.weights: cmd+=['--weights',a.weights]
    out=[]
    with chess.engine.SimpleEngine.popen_uci(cmd,timeout=60) as eng:
        for r in report['live']['bk']['positions']:
            board=chess.Board(r['fen']); played,ms=timed(lambda:eng.play(board,chess.engine.Limit(time=a.budget/1000),game=object(),info=chess.engine.INFO_ALL)); move=played.move.uci() if played.move else None
            out.append(dict(fen=r['fen'],move=move,legal=move in legal(board),hit=move in r['expected'],wall_ms=ms,info=played.info.get('string'),same_as_live=move==r['outcomes']['augment']['move']))
        # Ensure the actual integrated engine respects searchmoves, including a single legal root.
        b=chess.Board(); only=chess.Move.from_uci('a2a3'); played=eng.play(b,chess.engine.Limit(time=a.budget/1000),root_moves=[only],game=object()); root_ok=played.move==only
        stress=[]
        for ms in (1,5,250,1,250):
            allowed=[chess.Move.from_uci(m) for m in ('a2a3','e2e4')]
            played,elapsed=timed(lambda:eng.play(b,chess.engine.Limit(time=ms/1000),root_moves=allowed,game=object(),info=chess.engine.INFO_ALL))
            stress.append(dict(request_ms=ms,wall_ms=elapsed,move=played.move.uci() if played.move else None,legal=played.move in allowed,info=played.info.get('string')))
        if not all(x['legal'] for x in stress): raise ValueError('UCI short-deadline legality failed')
    if not root_ok or not all(r['legal'] for r in out): raise ValueError('UCI legality/searchmoves contract failed')
    return dict(engine_version=PLAYER_VERSION,proposal_method=PROPOSAL_METHOD,offline_proposal_method=report['method']['selected'],same_proposal_method=PROPOSAL_METHOD==report['method']['selected'],n=len(out),hits=sum(r['hit'] for r in out),legal=sum(r['legal'] for r in out),same_as_live=sum(r['same_as_live'] for r in out),verified=sum((r['info'] or '').startswith('augment verified ') for r in out),searchmoves_passed=root_ok,stress=stress,degraded=sum('degraded=1' in (r['info'] or '') for r in out),wall_ms=latency([r['wall_ms'] for r in out]),positions=out,note='Production UCI uses the fixed method; offline comparison may use a different method. Same-move agreement is descriptive, not an equivalence gate.')

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--stage',choices=('compare','uci'),default='compare'); p.add_argument('--assets',type=Path,default=ASSETS); p.add_argument('--weights'); p.add_argument('--device',default='xpu'); p.add_argument('--batch',type=positive,default=8); p.add_argument('--engine',required=True); p.add_argument('--depth',type=positive,default=8); p.add_argument('--timeout',type=positive,default=10000,help='v22 retrieval-cache identity, NOT live wall budget'); p.add_argument('--k',type=positive,default=5); p.add_argument('--llm-k',type=positive,default=5); p.add_argument('--beam-width',type=positive,default=16); p.add_argument('--seed',type=int,default=42); p.add_argument('--probes',type=positive,default=32); p.add_argument('--audit-n',type=positive,default=256); p.add_argument('--budget',type=positive,default=250); p.add_argument('--reserve-ms',type=positive,default=15); p.add_argument('--retrieve-fraction',type=float,default=.4); p.add_argument('--threads',type=positive,default=1); p.add_argument('--hash-mb',type=positive,default=16); p.add_argument('--validate',default=str(ROOT/'assets'/'rag_validate.jsonl')); p.add_argument('--audit',default=str(ROOT/'assets'/'rag_audit.jsonl')); p.add_argument('--validate-cache'); p.add_argument('--audit-cache'); p.add_argument('--prior',type=Path,default=ROOT/'data'/'KinGPT_compare.json'); p.add_argument('--reference',type=Path,default=ROOT/'data'/'KinGPT_reference.json'); p.add_argument('--baseline',type=Path,default=ROOT/'data'/'KinGPT_augment.json'); p.add_argument('--out',type=Path,default=ROOT/'data'/'KinGPT_augment_v24.json'); a=p.parse_args()
    if a.k>16 or a.llm_k>16 or a.beam_width<a.llm_k or not 0<a.retrieve_fraction<.65 or a.budget<max(50,3*a.reserve_ms): p.error('invalid budget/candidate parameters')
    if a.out.resolve()==a.baseline.resolve(): p.error('output must not overwrite v23 baseline')
    baseline=read_json(a.baseline)
    if baseline.get('version')!='0.1.23' or not baseline.get('complete') or 'uci' not in baseline: p.error('complete v23 baseline with UCI results required')
    a.engine=engine_path(a.engine); a.engine_sha256=sha256(a.engine); a.out.parent.mkdir(parents=True,exist_ok=True)
    if baseline['engine_sha256']!=a.engine_sha256: raise ValueError('baseline engine hash mismatch')
    for key in ('budget','device','batch','depth','k','llm_k','beam_width','reserve_ms','retrieve_fraction','threads','hash_mb','seed','probes','audit_n','timeout'):
        if baseline['settings'][key]!=getattr(a,key): raise ValueError('baseline settings mismatch: '+key)
    if a.stage=='uci':
        if not a.out.is_file(): p.error('Missing comparison report; first run MON=1 (stage compare).')
        report=read_json(a.out)
        if report.get('version')!=VERSION or report.get('baseline_sha256')!=sha256(a.baseline): raise ValueError('v24 report/baseline identity mismatch')
        for k in ('budget','device','batch','k','llm_k','beam_width','reserve_ms','retrieve_fraction','depth','threads','hash_mb'):
            if report['settings'][k]!=getattr(a,k): raise ValueError('UCI settings differ from benchmark: '+k)
        report['uci']=uci_test(a,report); report['uci_vs_v23']=uci_delta(report['uci'],baseline['uci']); write_report(a.out,report); print('UCI '+json.dumps({k:v for k,v in report['uci'].items() if k!='positions'})); print('UCI vs v23 '+json.dumps(report['uci_vs_v23'])); return
    prior=read_json(a.prior); ref=read_json(a.reference); model=KinGPT(a.assets,a.device,a.batch,a.weights)
    if baseline['signature']!=model.signature or baseline['prior_sha256']!=sha256(a.prior) or baseline['reference_sha256']!=sha256(a.reference): raise ValueError('historical reference identity mismatch')
    if not ref.get('complete') or not ref.get('reference',{}).get('gate',{}).get('passed') or ref['signature']!=model.signature: raise ValueError('need passed original KinGPT reference with same signature')
    report=dict(version=VERSION,complete=False,baseline_sha256=sha256(a.baseline),signature=model.signature,engine_sha256=a.engine_sha256,settings={k:str(v) if isinstance(v,Path) else v for k,v in vars(a).items()},prior_sha256=sha256(a.prior),reference_sha256=sha256(a.reference),notes=['AUDIT is reused historical regression data, not a fresh holdout.','No new Teacher labels: unknown CP remains null.','All live arms have the same requested wall budget; actual elapsed, deadline misses and background drain are recorded.','Verifier is local Stockfish single PV over the complete root union. No new neural weights.'])
    proposer=None
    try:
        records,report['provenance']=load_inputs(a,model,prior); report['coverage']={}
        for kind,rs in records.items():
            c=coverage(rs,a.llm_k); report['coverage'][kind]=c; print('Coverage '+kind+' '+json.dumps({k:v for k,v in c.items() if k!='positions'}),flush=True)
        write_report(a.out,report)
        proposer=Proposer(model,a.llm_k,'exact',a.beam_width); report['method']=probe_methods(proposer,records['validate'],a); proposer.method=report['method']['selected']; print('Proposal '+json.dumps({k:v for k,v in report['method'].items() if k!='positions'}),flush=True); write_report(a.out,report)
        # Replay exactly the historical live positions in their original order.
        # Fresh SF searches are stochastic/time-sensitive; compare paired results.
        report['live']={}; report['versus_v23']={}
        for kind in ('audit','bk'):
            old=baseline['live'][kind]['positions']; byfen={r['fen6']:r for r in records[kind]}
            rs=[byfen[r['fen']] for r in old]
            if len(rs)!=(a.audit_n if kind=='audit' else 24) or any(r['expected']!=o['expected'] for r,o in zip(rs,old)): raise ValueError('historical sample mismatch '+kind)
            identity=dict(version=VERSION,signature=model.signature,engine=a.engine_sha256,prior=report['prior_sha256'],baseline=report['baseline_sha256'],method=proposer.method,settings={k:getattr(a,k) for k in ('depth','k','llm_k','beam_width','budget','reserve_ms','retrieve_fraction','threads','hash_mb','seed')},inputs=json_hash([(r['fen6'],r['expected']) for r in rs]),modes=list(MODES))
            journal=ROOT/'data'/f'KinGPT_augment_v24_live_{kind}_{json_hash(identity)[:24]}.jsonl'
            rows=run_live(rs,proposer,a,kind,journal,identity); summary=summarize_live(rows); report['live'][kind]=dict(summary=summary,positions=rows,journal=str(journal),journal_sha256=sha256(journal))
            report['versus_v23'][kind]=historical_delta(rows,old)
            for mode,m in summary.items():
                d=report['versus_v23'][kind][mode]
                print(f'{kind:5} {mode:19} hit={m["hits"]}/{m["n"]} dV23={d["hit_delta"]:+d} legal={m["legal"]} verified={m["verified"]} fallback={m["fallbacks"]} sf_only={m["sf_only_verified"]} median={m["wall_ms"]["median"]:.2f}ms',flush=True)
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
        report['robustness']=dict(all_live_legal=all(m['legal']==m['n'] for kind in ('audit','bk') for m in report['live'][kind]['summary'].values()),kv_equivalent=report['method']['equivalent'],kv_selected=report['method']['selected']=='kv',degraded_verified={kind:report['live'][kind]['summary']['augment']['sf_only_verified'] for kind in ('audit','bk')},emergency={kind:{mode:m['emergency'] for mode,m in report['live'][kind]['summary'].items()} for kind in ('audit','bk')})
        report['complete']=True; print('Decision '+json.dumps(report['decision']),flush=True); print('Robustness '+json.dumps(report['robustness']),flush=True)
    except (Exception,KeyboardInterrupt) as exc: report['error']=str(exc) or type(exc).__name__; raise
    finally:
        if proposer is not None: proposer.close()
        write_report(a.out,report); print('Report: '+str(a.out),flush=True)
if __name__=='__main__': main()
