#!/usr/bin/env python3
"""Read-only MiniMind-RAG diagnostic v0.1.20. No deep teacher searches, no production writes."""
import argparse
import hashlib
import json
import math
import random
import statistics
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'src'))
from RAG_common import ROOT, Progress, fen_key, positive
from RAG_policy import (VERSION as POLICY_VERSION, VOCAB, IDS, MAX_K, DEFAULT_TOKENIZER,
                        device_for, load_tokenizer, model_factory, load_weights, prefix_ids, masked_logits,
                        rank_candidates)
from RAG_trainer import digest_file, batchify, score_key, teacher_target, phase
from RAG_retriever import StockfishRetriever, parse_board, engine_path
from RAG_audit import exact_score, compare

VERSION = '0.1.20'


def mean(x):
    return statistics.mean(x) if x else None


def hist(x):
    return dict(Counter(str(v) for v in x))


def read_rows(path):
    rows = {}
    with open(path, encoding='utf-8-sig') as f:
        for n, line in enumerate(f, 1):
            if not line.strip(): continue
            r = json.loads(line); key = fen_key(r)
            if key in rows: raise ValueError(f'{path}:{n}: duplicate FEN')
            rows[key] = r
    if not rows: raise ValueError(f'empty set: {path}')
    return rows


def read_cache(path):
    items = {}
    with open(path, encoding='utf-8-sig') as f:
        for n, line in enumerate(f, 1):
            if not line.strip(): continue
            r = json.loads(line); key = fen_key(r)
            if key in items: raise ValueError(f'{path}:{n}: duplicate cache FEN')
            items[key] = r
    return items


def cache_for(path, rows, a, explicit=None):
    # Exact formula from RAG_trainer.py v0.1.14. No call to enrich() (it writes).
    key = hashlib.sha256(json.dumps([digest_file(path),a.engine,a.engine_sha256,a.depth,a.timeout,a.k,POLICY_VERSION]).encode()).hexdigest()[:24]
    expected = ROOT/'data'/f'RAG_retrieval_{key}.jsonl'
    if explicit:
        found = Path(explicit); provenance = 'explicit_unverified_settings'
    elif expected.is_file():
        found = expected; provenance = 'exact_trainer_cache_key'
    else:
        matches=[]
        for candidate in sorted((ROOT/'data').glob('RAG_retrieval_*.jsonl')):
            try:
                items=read_cache(candidate)
                if items.keys()==rows.keys(): matches.append(candidate)
            except (ValueError,KeyError,TypeError): continue
        if len(matches)!=1:
            raise ValueError(f'cache {expected} missing; exact FEN matches={list(map(str,matches))}; set explicit --train-cache/--validate-cache or correct trainer settings. No regeneration performed.')
        found=matches[0]; provenance='unique_fen_match_unverified_settings'
    items=read_cache(found)
    if items.keys()!=rows.keys():
        raise ValueError(f'{found}: missing {len(rows.keys()-items.keys())}, extra {len(items.keys()-rows.keys())} FEN')
    return items, dict(path=str(found.resolve()),sha256=digest_file(found),provenance=provenance,expected=str(expected))


def inspect_row(key,row,item,k):
    """Return normalized diagnostic record; fail on a contract violation, not on weak labels."""
    board=parse_board(key); legal={m.uci() for m in board.legal_moves}
    t=row['teacher']; best=t['best_move']; scores=t['candidates']
    if t.get('perspective')!='side_to_move' or t.get('turn')!=key.split()[1]: raise ValueError('teacher POV/turn mismatch')
    if best not in legal or not scores: raise ValueError('missing/illegal teacher best move')
    known={r['move']:r for r in scores}
    if len(known)!=len(scores) or best not in known or not set(known)<=legal: raise ValueError('invalid teacher candidates')
    if scores[0]['move']!=best or scores[0].get('rank')!=1: raise ValueError('teacher best/rank mismatch')
    candidates=item['retrieval']; moves=item['moves']; extra=item.get('teacher_extra',[])
    if not 1<=len(moves)<=k or len(set(moves))!=len(moves) or not set(moves)<=legal: raise ValueError('illegal/duplicate/empty retrieval')
    if moves!=[r['move'] for r in candidates] or [r.get('rank') for r in candidates]!=list(range(1,len(moves)+1)): raise ValueError('retrieval list/rank mismatch')
    if len(moves)!=min(k,len(legal)): raise ValueError('incomplete MultiPV')
    if any(r['move'] not in legal for r in extra): raise ValueError('illegal teacher extra')
    if any(r['move'] in known for r in extra) or len({r['move'] for r in extra})!=len(extra): raise ValueError('duplicate teacher extra')
    combined={**known,**{r['move']:r for r in extra}}
    covered=best in moves
    if 'covered' in item and bool(item['covered'])!=covered: raise ValueError('cached coverage mismatch')
    # Cached targets must match exactly the actual production trainer contract.
    target=None
    if covered or all(m in combined for m in moves):
        target=teacher_target(t,moves,extra)
    if 'target' in item and (target is None or target!=item['target']): raise ValueError('cached target does not match trainer label')
    for s in [*scores,*extra,*candidates]:
        cp,mate=s.get('cp'),s.get('mate')
        if (cp is None)==(mate is None) or (cp is not None and (not isinstance(cp,(int,float)) or isinstance(cp,bool) or not math.isfinite(cp))) or (mate is not None and (not isinstance(mate,int) or isinstance(mate,bool))): raise ValueError('invalid CP/mate representation')
        # Bounds are legitimate but not exact; excluded from quality estimates below.
    # Comparison with independently ranked exact scores, including contradictions.
    exact={m:s for m,s in combined.items() if exact_score(s) is not None}
    better=[m for m in moves if m in exact and best in exact and score_key(exact[m])>score_key(exact[best])]
    return dict(fen=key,moves=moves,target=target,best=best,covered=covered,retrieval=candidates,
                scores=combined,teacher_settings=[t.get('requested_depth'),t.get('timeout_ms'),t.get('engine')],
                teacher_depth=known[best].get('depth'),retriever_depth=candidates[0].get('depth'),
                teacher_bound=exact_score(known[best]) is None,target_bound=target is not None and exact_score(combined.get(target)) is None,
                contradictions=better,extra_count=len(extra),stratum=row.get('stratum') or {},legal_count=len(legal))


def collect(rows,items,k,label):
    out=[]; failures=[]; bar=Progress(label,len(rows))
    for i,(key,row) in enumerate(rows.items(),1):
        try: out.append(inspect_row(key,row,items[key],k))
        except Exception as exc: failures.append(dict(fen=key,error=str(exc)))
        bar.update(i,i==len(rows))
    return out,failures


def retrieve_audit(rows,a):
    items={}; failures=[]; bar=Progress('Retrieve audit',len(rows))
    # Shallow local Stockfish only; settings match training, not arbitrary live API chain.
    with StockfishRetriever(a.engine,a.depth,a.timeout) as ret:
        for i,key in enumerate(rows,1):
            try:
                candidates=ret.analyse(parse_board(key),a.k)
                items[key]=dict(moves=[r['move'] for r in candidates],retrieval=candidates)
            except Exception as exc: failures.append(dict(fen=key,error=str(exc)))
            bar.update(i,i==len(rows))
    return items,failures


def metadata(rows):
    n=len(rows)
    gaps=[]; all_cp=0
    for r in rows:
        s=r['scores']; vals=[exact_score(s.get(m)) for m in r['moves']]
        if len(vals)>1 and all(v is not None and v[0]=='cp' for v in vals):
            all_cp+=1; vals=sorted((v[1] for v in vals),reverse=True); gaps.append(vals[0]-vals[1])
    return dict(positions=n,covered=sum(r['covered'] for r in rows),teacher_settings=hist(tuple(r['teacher_settings']) for r in rows),
                teacher_depth=hist(r['teacher_depth'] for r in rows),retriever_depth=hist(r['retriever_depth'] for r in rows),
                teacher_deeper=sum(isinstance(r['teacher_depth'],int) and isinstance(r['retriever_depth'],int) and r['teacher_depth']>r['retriever_depth'] for r in rows),
                teacher_bound=sum(r['teacher_bound'] for r in rows),target_bound=sum(r['target_bound'] for r in rows),
                contradictions=sum(bool(r['contradictions']) for r in rows),restricted_extra_positions=sum(r['extra_count']>0 for r in rows),
                target_available=sum(r['target'] is not None for r in rows),k=hist(len(r['moves']) for r in rows),
                target_provider_rank=hist(r['moves'].index(r['target'])+1 for r in rows if r['target'] is not None),
                strata={f:hist(r['stratum'].get(f) for r in rows) for f in ('phase','material_state','complexity')},
                exact_all_candidate_cp_positions=all_cp,top_two_cp_gap_bins=hist('0..10' if g<=10 else '11..30' if g<=30 else '31..100' if g<=100 else '>100' for g in gaps))


def play_order(r):
    # Match RAG_play.py v0.1.15 using its reconstructed six-field FEN.
    fen=parse_board(r['fen']).fen(en_passant='fen'); moves=sorted(r['moves'])
    random.Random(int.from_bytes(hashlib.sha256(fen.encode()).digest()[:8],'big')).shuffle(moves)
    return moves


def tensors(items,tok,device,orders):
    """Explicit-order batch, also checked against production batchify separately."""
    import torch
    seq=[prefix_ids(tok,r['fen'],m) for r,m in zip(items,orders)]
    lengths=[len(s) for s in seq]; n=max(lengths)
    x=torch.tensor([s+[3]*(n-len(s)) for s in seq],device=device)
    mask=torch.tensor([[1]*len(s)+[0]*(n-len(s)) for s in seq],device=device)
    counts=torch.tensor([len(m) for m in orders],device=device)
    return x,mask,torch.tensor(lengths,device=device),counts


def predict(model,tok,device,rows,batch,order_fn,label):
    import torch
    model.eval(); out=[]; bar=Progress(label,len(rows))
    with torch.inference_mode():
        for i in range(0,len(rows),batch):
            part=rows[i:i+batch]; orders=[order_fn(r) for r in part]
            z=masked_logits(model,*tensors(part,tok,device,orders)); p=z.softmax(-1).cpu().tolist()
            for r,m,prob in zip(part,orders,p):
                pr=dict(zip(m,prob[:len(m)]))
                if not all(math.isfinite(v) for v in pr.values()) or abs(sum(pr.values())-1)>1e-5: raise ValueError('invalid policy probabilities')
                pick=max(m,key=pr.get); out.append(dict(move=pick,p=pr,slot=m.index(pick)+1))
            bar.update(len(out),len(out)==len(rows))
    return out


def paired_ci(d):
    """Normal approximate paired 95% interval; descriptive on correlated FENs."""
    if not d: return dict(n=0,mean=None,ci95=None)
    m=mean(d); se=statistics.stdev(d)/math.sqrt(len(d)) if len(d)>1 else None
    return dict(n=len(d),mean=m,ci95=[m-1.96*se,m+1.96*se] if se is not None else None)


def evaluate(rows,pred):
    # Same candidates and denominator for every strategy. A random hit is expected, not simulated.
    n=len(rows); target_rows=[i for i,r in enumerate(rows) if r['target'] is not None]
    nontrivial=[i for i in target_rows if len(rows[i]['moves'])>1]
    def rates(indices,field):
        return dict(n=len(indices),neural=mean([int(pred[i]['move']==rows[i][field]) for i in indices]),
                    first=mean([int(rows[i]['moves'][0]==rows[i][field]) for i in indices]),
                    random=mean([int(rows[i][field] in rows[i]['moves'])/len(rows[i]['moves']) for i in indices]),
                    oracle=mean([int(rows[i][field] in rows[i]['moves']) for i in indices]),
                    paired_neural_minus_first=paired_ci([int(pred[i]['move']==rows[i][field])-int(rows[i]['moves'][0]==rows[i][field]) for i in indices]))
    cp=[]; strict_cp=[]; random_cp=[]; outcomes=defaultdict(Counter); severe=Counter(); individual=[]
    for r,p in zip(rows,pred):
        best=r['scores'].get(r['best']); first=r['moves'][0]; s=r['scores']
        ncmp=compare(best,s.get(p['move'])); fcmp=compare(best,s.get(first))
        if ncmp['cp_loss'] is not None and fcmp['cp_loss'] is not None:
            pair=(ncmp['cp_loss'],fcmp['cp_loss']); cp.append(pair)
            evaluations=[best,s[first],s[p['move']]]
            if all(e.get('analysis')=='multipv' and isinstance(e.get('depth'),int) for e in evaluations) and len({e['depth'] for e in evaluations})==1: strict_cp.append(pair)
        all_cmp=[compare(best,s.get(m))['cp_loss'] for m in r['moves']]
        if all(v is not None for v in all_cmp): random_cp.append((ncmp['cp_loss'],fcmp['cp_loss'],mean(all_cmp)))
        # Mate transitions paired only when both strategies have exact comparable scores (CP or mate).
        if exact_score(best) is not None and exact_score(s.get(first)) is not None and exact_score(s.get(p['move'])) is not None:
            for name,c in [('neural',ncmp),('first',fcmp)]:
                outcomes[name][c['mate_outcome'] or 'cp->cp']+=1
                if c['cp_loss'] is not None and c['cp_loss']>=200: severe[name]+=1
        individual.append(dict(fen=r['fen'],teacher=r['best'],target=r['target'],moves=r['moves'],first=first,neural=p['move'],probabilities=p['p'],slot=p['slot'],neural_comparison=ncmp,first_comparison=fcmp,covered=r['covered'],stratum=r['stratum']))
    return dict(global_best=rates(list(range(n)),'best'),available_target=rates(target_rows,'target'),nontrivial_target=rates(nontrivial,'target'),
                uniform_loss=mean([math.log(len(rows[i]['moves'])) for i in target_rows]),
                neural_loss=mean([-math.log(max(1e-30,pred[i]['p'][rows[i]['target']])) for i in target_rows]),
                max_probability_by_k={str(k):mean([max(p['p'].values()) for r,p in zip(rows,pred) if len(r['moves'])==k]) for k in sorted({len(r['moves']) for r in rows})},
                selected_slot=hist(p['slot'] for p in pred),paired_cp=dict(n=len(cp),neural=mean([x[0] for x in cp]),first=mean([x[1] for x in cp]),neural_median=statistics.median([x[0] for x in cp]) if cp else None,first_median=statistics.median([x[1] for x in cp]) if cp else None,neural_minus_first=paired_ci([x[0]-x[1] for x in cp])),
                same_depth_multipv_cp=dict(n=len(strict_cp),neural=mean([x[0] for x in strict_cp]),first=mean([x[1] for x in strict_cp]),neural_minus_first=paired_ci([x[0]-x[1] for x in strict_cp])),
                all_candidate_cp=dict(n=len(random_cp),neural=mean([x[0] for x in random_cp]),first=mean([x[1] for x in random_cp]),random=mean([x[2] for x in random_cp])),
                paired_mate_outcomes={k:dict(v) for k,v in outcomes.items()},paired_severe_cp=dict(severe)), individual


def decode_labels(examples,x,mask,lengths,counts,y):
    # Decode the exact tokens consumed by the model, without relying on the original candidate order.
    reverse={v:k for k,v in VOCAB.items()}
    for r,seq,ln,count,target,msk in zip(examples,x.cpu().tolist(),lengths.cpu().tolist(),counts.cpu().tolist(),y.cpu().tolist(),mask.cpu().tolist()):
        ts=[reverse[i] for i in seq[:ln]]; begin=ts.index('<rag>'); end=ts.index('</rag>')
        decoded=[]; current=None
        for t in ts[begin+1:end]:
            if t in IDS:
                if current is not None: decoded.append(current)
                if t!=IDS[len(decoded)]: raise ValueError('noncontiguous candidate tokens')
                current=''
            elif current is not None: current+=t
            else: raise ValueError('invalid candidate prefix')
        if current is not None: decoded.append(current)
        if ts[0]!='<s>' or ''.join(ts[1:begin])!=r['fen'] or set(decoded)!=set(r['moves']) or len(decoded)!=count or decoded[target]!=r['target'] or ts[-1]!='<choose>' or msk!=[1]*ln+[0]*(len(seq)-ln) or any(v!=3 for v in seq[ln:]):
            raise ValueError('decoded target/padding mismatch')


def check_all_tokens(rows,tok,a,label):
    import torch
    rng=random.Random(a.seed+9001); done=0; bar=Progress(label,len(rows))
    for i in range(0,len(rows),a.batch):
        part=rows[i:i+a.batch]; values=batchify(part,tok,rng,torch.device('cpu'))
        decode_labels(part,*values); done+=len(part); bar.update(done,done==len(rows))
    return done


def contract_checks(model,tok,device,rows,seed):
    import torch
    # Include different sequence lengths/K and promotion if available.
    examples=[]
    for k in sorted({len(r['moves']) for r in rows}):
        examples.append(next(r for r in rows if len(r['moves'])==k and r['target'] is not None))
    examples+=random.Random(seed).sample([r for r in rows if r['target'] is not None],min(64,sum(r['target'] is not None for r in rows)))
    rng=random.Random(seed); x,mask,lengths,counts,y=batchify(examples,tok,rng,device)
    decode_labels(examples,x,mask,lengths,counts,y)
    model.eval()
    with torch.inference_mode():
        z=masked_logits(model,x,mask,lengths,counts)
        raw=model(input_ids=x,attention_mask=mask,use_cache=False).logits
        for i,(ln,k) in enumerate(zip(lengths.tolist(),counts.tolist())):
            manual=raw[i,ln-1,[VOCAB[c] for c in IDS[:k]]].float()
            if not torch.allclose(z[i,:k],manual,rtol=1e-5,atol=1e-5) or not torch.isneginf(z[i,k:]).all(): raise ValueError('wrong logit position or mask')
        errors=[]
        for i in range(min(len(examples),16)):
            ln=int(lengths[i]); k=int(counts[i]); single=masked_logits(model,x[i:i+1,:ln],mask[i:i+1,:ln],lengths[i:i+1],counts[i:i+1])
            errors.append(float((z[i,:k].softmax(-1)-single[0,:k].softmax(-1)).abs().max()))
        # Independently verify production inference path agrees for same candidate order.
        prod_errors=[]
        for r in examples[:8]:
            m=play_order(r); single=rank_candidates(model,tok,r['fen'],m,device)
            zz=masked_logits(model,*tensors([r],tok,device,[m])).softmax(-1)[0,:len(m)].cpu().tolist()
            prod_errors.append(max(abs(dict(single)[mv]-p) for mv,p in zip(m,zz)))
    return dict(decoded_examples=len(examples),max_padded_vs_single_probability_error=max(errors),max_production_vs_batch_probability_error=max(prod_errors),passed=max(errors)<.002 and max(prod_errors)<.002)


def probe_model(tok,device,rows,a,permute):
    """Actual production model and loss. No saved weights; deliberately overfit TRAIN only."""
    import torch
    torch.manual_seed(a.seed); model=model_factory().to(device)
    opt=torch.optim.AdamW(model.parameters(),lr=a.lr,betas=(.9,.95),weight_decay=.1)
    rng=random.Random(a.seed+1); fixed={r['fen']:rng.sample(r['moves'],len(r['moves'])) for r in rows}
    eval_orders=[fixed]
    if permute:
        for s in range(3):
            rgen=random.Random(a.seed+100+s); eval_orders.append({r['fen']:rgen.sample(r['moves'],len(r['moves'])) for r in rows})
    groups=defaultdict(list)
    for name,param in model.named_parameters():
        group='.'.join(name.split('.')[:3]) if name.startswith('model.layers.') else name.split('.')[0]+'.'+name.split('.')[1] if '.' in name else name
        groups[group].append((name,param))
    initial={n:p.detach().cpu().clone() for n,p in model.named_parameters()}
    def assess(orders):
        model.eval(); losses=[]; hits=0; total=0
        with torch.inference_mode():
            for mapping in orders:
                for i in range(0,len(rows),a.batch):
                    part=rows[i:i+a.batch]; ms=[mapping[r['fen']] for r in part]
                    y=torch.tensor([m.index(r['target']) for r,m in zip(part,ms)],device=device)
                    z=masked_logits(model,*tensors(part,tok,device,ms)); losses+=torch.nn.functional.cross_entropy(z,y,reduction='none').cpu().tolist(); hits+=int((z.argmax(-1)==y).sum()); total+=len(part)
        return dict(loss=mean(losses),accuracy=hits/total,observations=total)
    history=[dict(step=0,**assess(eval_orders))]; gradient={}; clipped=[]; step=0; last_check=0
    threshold=.90 if permute else .95; loss_limit=.35 if permute else .20
    bar=Progress('Mem shuffle' if permute else 'Mem fixed',a.steps)
    while step<a.steps:
        order=list(rows); rng.shuffle(order)
        for i in range(0,len(order),a.batch):
            if step>=a.steps: break
            part=order[i:i+a.batch]; model.train(); opt.zero_grad(set_to_none=True)
            if permute: # literally use trainer's batchify, including target permutation.
                x,mask,ln,k,y=batchify(part,tok,rng,device)
            else:
                ms=[fixed[r['fen']] for r in part]; x,mask,ln,k=tensors(part,tok,device,ms); y=torch.tensor([m.index(r['target']) for r,m in zip(part,ms)],device=device)
            z=masked_logits(model,x,mask,ln,k); loss=torch.nn.functional.cross_entropy(z,y)
            if not torch.isfinite(loss): raise ValueError('nonfinite probe loss')
            loss.backward()
            norm=torch.nn.utils.clip_grad_norm_(model.parameters(),1.,error_if_nonfinite=True); clipped.append(float(norm))
            if step==0:
                for name,params in groups.items():
                    grads=[p.grad.detach() for _,p in params if p.grad is not None]
                    gradient[name]=dict(parameters=len(params),with_grad=len(grads),l2=math.sqrt(sum(float(g.float().square().sum()) for g in grads)),finite=all(bool(torch.isfinite(g).all()) for g in grads))
            opt.step(); step+=1; bar.update(step)
        if step>=a.steps or step-last_check>=20:
            result=assess(eval_orders); history.append(dict(step=step,**result)); last_check=step
            if result['accuracy']>=threshold and result['loss']<=loss_limit: break
    print(file=sys.stderr)
    delta={}
    for name,params in groups.items():
        delta[name]=math.sqrt(sum(float((p.detach().cpu()-initial[n]).float().square().sum()) for n,p in params))
    final=history[-1]; fixed_result=assess([fixed]); unseen=[]
    for s in range(4):
        rr=random.Random(a.seed+500+s); unseen.append({r['fen']:rr.sample(r['moves'],len(r['moves'])) for r in rows})
    unseen_result=assess(unseen)
    return dict(positions=len(rows),steps=step,history=history,gradient_after_clip_first_step=gradient,weight_delta_l2=delta,unclipped_grad_norm=dict(min=min(clipped),max=max(clipped),median=statistics.median(clipped)),fixed_eval=fixed_result,new_permutations_eval=unseen_result,
                passed=(final['accuracy']>=threshold and final['loss']<=loss_limit and (not permute or (unseen_result['accuracy']>=threshold and unseen_result['loss']<=loss_limit)) and all(v['finite'] and v['l2']>0 for v in gradient.values()) and all(v>0 for v in delta.values())))


def sensitivity(model,tok,device,rows,a):
    rows=random.Random(a.seed+99).sample([r for r in rows if len(r['moves'])>1],min(256,sum(len(r['moves'])>1 for r in rows)))
    if not rows: return dict(n=0)
    preds=[]
    for i in range(4):
        rng=random.Random(a.seed+200+i)
        preds.append(predict(model,tok,device,rows,a.batch,lambda r:rng.sample(r['moves'],len(r['moves'])),f'Perm {i+1}'))
    return dict(n=len(rows),permutations=4,all_same_move_rate=mean([len({p[j]['move'] for p in preds})==1 for j in range(len(rows))]),
                mean_pairwise_move_agreement=mean([int(preds[x][j]['move']==preds[y][j]['move']) for j in range(len(rows)) for x in range(4) for y in range(x)]),
                mean_probability_range=mean([max(p[j]['p'][m] for p in preds)-min(p[j]['p'][m] for p in preds) for j,r in enumerate(rows) for m in r['moves']]),
                selected_slots=hist(p['slot'] for pred in preds for p in pred))


def features(row,idx):
    """Diagnostic-only shallow provider features, no teacher inputs; rank and CP/mate separate."""
    s=row['retrieval'][idx]; b=row['retrieval'][0]; cp=s.get('cp'); bcp=b.get('cp'); mate=s.get('mate')
    # bounded CP differences; explicit mate and missing indicators, rank one-hot.
    gap=max(-10.,min(10.,(cp-bcp)/100)) if cp is not None and bcp is not None else 0.
    return [float(idx==i) for i in range(MAX_K)]+[gap,abs(gap),float(cp is None),float(mate is not None and mate>0),float(mate is not None and mate<0),1./max(1,abs(mate)) if mate else 0.,float(s.get('lowerbound',False) or s.get('upperbound',False))]


def shallow_probe(train,sets):
    """Fit one fixed small linear reranker on TRAIN only, for information-value diagnostic."""
    import torch
    def arrays(rows):
        xx=[]; mask=[]; yy=[]; selected=[]
        for r in rows:
            if r['target'] is None: continue
            k=len(r['moves']); fs=[features(r,i) for i in range(k)]; width=len(fs[0]); xx.append(fs+[[0.]*width]*(MAX_K-k)); mask.append([False]*k+[True]*(MAX_K-k)); yy.append(r['moves'].index(r['target'])); selected.append(r)
        return torch.tensor(xx,dtype=torch.float32),torch.tensor(mask,dtype=torch.bool),torch.tensor(yy,dtype=torch.long),selected
    x,mask,y,_=arrays(train)
    torch.manual_seed(42); model=torch.nn.Linear(x.shape[-1],1,bias=False); opt=torch.optim.AdamW(model.parameters(),lr=.03,weight_decay=.01)
    for _ in range(100):
        opt.zero_grad(); z=model(x).squeeze(-1).masked_fill(mask,float('-inf')); loss=torch.nn.functional.cross_entropy(z,y); loss.backward(); opt.step()
    results={}
    with torch.inference_mode():
        for name,rows in sets.items():
            x,mask,y,selected=arrays(rows)
            if not selected: results[name]=dict(n=0); continue
            z=model(x).squeeze(-1).masked_fill(mask,float('-inf')); picks=z.argmax(-1); hits=(picks==y).tolist(); first=(y==0).tolist()
            results[name]=dict(n=len(y),accuracy=mean(hits),first=mean(first),loss=float(torch.nn.functional.cross_entropy(z,y)),paired_minus_first=paired_ci([int(h)-int(f) for h,f in zip(hits,first)]))
    return results


def bratko_probe(model,tok,device,a):
    import chess
    import runpy
    spec=runpy.run_path(str(Path(__file__).with_name('RAG_Bratko-Kopec.py')))
    cases=[chess.Board.from_epd(s) for s in spec['EPD'].splitlines()]
    if len(cases)!=24: raise ValueError('expected 24 BK cases')
    rows=[]; expected=[]; bar=Progress('BK paired',24)
    with StockfishRetriever(a.engine,a.depth,a.timeout) as ret:
        for i,(board,ops) in enumerate(cases,1):
            moves=[r['move'] for r in ret.analyse(board,a.k)]
            if not moves or len(moves)!=min(a.k,board.legal_moves.count()) or len(set(moves))!=len(moves): raise ValueError('incomplete BK retrieval')
            rows.append(dict(fen=fen_key({'fen':board.fen(en_passant='fen')}),moves=moves))
            expected.append(set(m.uci() for m in ops['bm'])); bar.update(i,i==24)
    pred=predict(model,tok,device,rows,a.batch,play_order,'BK policy')
    positions=[]
    for i,(r,exp,pr) in enumerate(zip(rows,expected,pred),1):
        positions.append(dict(id=i,category='lever' if i in spec['LEVERS'] else 'tactical',expected=sorted(exp),candidates=r['moves'],first=r['moves'][0],neural=pr['move'],first_hit=r['moves'][0] in exp,neural_hit=pr['move'] in exp,oracle_hit=bool(exp.intersection(r['moves'])),random_expected=len(exp.intersection(r['moves']))/len(r['moves'])))
    def agg(rs):
        return dict(n=len(rs),first=sum(r['first_hit'] for r in rs),neural=sum(r['neural_hit'] for r in rs),oracle=sum(r['oracle_hit'] for r in rs),random_expected=sum(r['random_expected'] for r in rs))
    return dict(overall=agg(positions),tactical=agg([r for r in positions if r['category']=='tactical']),lever=agg([r for r in positions if r['category']=='lever']),positions=positions)


def verdict(report):
    """Predeclared, conservative gating; not a strength certification."""
    if report.get('error') or not report.get('complete') or any(report.get('contract_failures',{}).values()) or not report.get('contract',{}).get('passed'):
        return dict(status='BLOCK_INTEGRITY',reason='Data, cache, label, mask or inference contract failed; correct the reported defect before scaling.')
    if report.get('checkpoint_replay',{}).get('matches') is False:
        return dict(status='BLOCK_CHECKPOINT_REPLAY',reason='Loaded checkpoint does not reproduce its stored VALID metrics with current data, seed, batch and cache. Confirm provenance or correct inference before scaling.')
    probes=report.get('memorization',{})
    if not probes.get('fixed',{}).get('passed'):
        return dict(status='HOLD_LEARNABILITY_FIXED',reason='Fixed 128-example overfit gate failed within the bounded budget. Do not scale; inspect gradients/updates and learning curves. Failure does not by itself prove a software bug.')
    if not probes.get('shuffled',{}).get('passed'):
        return dict(status='HOLD_LEARNABILITY_SHUFFLED',reason='Fixed-order learning worked but randomized candidate-ID learning did not meet the gate. Do not scale unchanged.')
    v=report['evaluation']['validate']['global_best']; headroom=v['oracle']-v['first']
    md=report['metadata']; quality=[]
    for name in ('train','validate','audit'):
        m=md[name]; n=m['positions']
        if not n or max(m['teacher_bound'],m['target_bound'])/n>.05: quality.append(name+': >5% non-exact teacher/target labels')
        if n and m['teacher_deeper']/n<.90: quality.append(name+': teacher depth not greater than retriever in >10%')
        if n and m['contradictions']/n>.05: quality.append(name+': >5% stored exact scores contradict best move (may be restricted-root comparisons)')
    if quality: return dict(status='HOLD_LABEL_QUALITY',reason='; '.join(quality),headroom=headroom)
    if any(x['provenance']!='exact_trainer_cache_key' for x in report['cache'].values()):
        return dict(status='HOLD_CACHE_PROVENANCE',reason='Existing cache matched FENs but its engine/settings could not be authenticated; confirm actual training configuration before scaling.',headroom=headroom)
    if headroom<.05: return dict(status='HOLD_LOW_HEADROOM',reason='Validation oracle improves on first recommendation by less than 5 percentage points. Little room for this selector under current provider settings.',headroom=headroom)
    return dict(status='GO_100K_CONTROLLED',reason='Integrity, bounded memorization and label/headroom gates passed. Larger controlled training is justified, not guaranteed to beat Stockfish; retain same independent audit and compare paired CP loss and top-1.',headroom=headroom)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('train','validate','audit'):
        p.add_argument('--'+name,default=str(ROOT/'assets'/f'rag_{name}.jsonl'))
    p.add_argument('--weights',default=str(ROOT/'assets/checkpoints/rag/best.pt')); p.add_argument('--tokenizer',default=str(DEFAULT_TOKENIZER)); p.add_argument('--engine',required=True)
    p.add_argument('--device',choices=['auto','cpu','cuda','xpu','mps'],default='auto'); p.add_argument('--depth',type=positive,default=8); p.add_argument('--timeout',type=positive,default=10000); p.add_argument('--k',type=positive,default=5)
    p.add_argument('--batch',type=positive,default=32); p.add_argument('--seed',type=int,default=42); p.add_argument('--lr',type=float,default=3e-4); p.add_argument('--memory-sample',type=positive,default=128); p.add_argument('--steps',type=positive,default=400,help='maximum optimizer steps per memorization probe'); p.add_argument('--train-cache'); p.add_argument('--validate-cache'); p.add_argument('--out',default=None); p.add_argument('--version',action='version',version=VERSION)
    a=p.parse_args()
    if a.k>MAX_K or not math.isfinite(a.lr) or a.lr<=0: p.error('invalid K or LR')
    data=ROOT/'data'; data.mkdir(parents=True,exist_ok=True)
    out=(data/(a.out or f'RAG_diagnose_{time.time_ns()}.json')).resolve()
    if not out.is_relative_to(data.resolve()) or out.suffix!='.json' or out.exists() or not out.name.startswith('RAG_diagnose_'): p.error('--out must be a new RAG_diagnose_*.json under data/')
    started=time.monotonic(); report=dict(version=VERSION,complete=False,settings=vars(a).copy(),gates=dict(fixed_accuracy=.95,fixed_loss=.20,shuffle_accuracy=.90,shuffle_loss=.35,max_steps_per_probe=a.steps,min_headroom=.05,max_nonexact_fraction=.05,min_teacher_deeper_fraction=.90,max_contradiction_fraction=.05,padding_probability_tolerance=.002),cache={},metadata={},contract_failures={},evaluation={},memorization={})
    def write():
        report['wall_seconds']=time.monotonic()-started
        temp=out.with_suffix('.tmp'); temp.write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False)+'\n',encoding='utf-8'); temp.replace(out)
    try:
        import torch
        a.engine=engine_path(a.engine); a.engine_sha256=digest_file(a.engine); report['engine']=dict(path=a.engine,sha256=a.engine_sha256)
        device=device_for(a.device); report['device']=str(device); report['torch']=torch.__version__
        paths={name:getattr(a,name) for name in ('train','validate','audit')}; raw={name:read_rows(path) for name,path in paths.items()}
        report['input_sha256']={name:digest_file(path) for name,path in paths.items()}; report['checkpoint_sha256']=digest_file(a.weights)
        for x,y in [('train','validate'),('train','audit'),('validate','audit')]:
            overlap=raw[x].keys() & raw[y].keys()
            if overlap: raise ValueError(f'{x}/{y} overlap {len(overlap)} FENs')
        rows={}
        for name in ('train','validate'):
            items,report['cache'][name]=cache_for(paths[name],raw[name],a,getattr(a,name+'_cache'))
            rows[name],report['contract_failures'][name]=collect(raw[name],items,a.k,'Check '+name)
            report['metadata'][name]=metadata(rows[name]); write()
        # Even on a failed train cache, keep complete useful diagnostics but avoid unsafe model work.
        if any(report['contract_failures'].values()): raise ValueError('TRAIN/VALIDATE contract failures; see report')
        items,failures=retrieve_audit(raw['audit'],a)
        rows['audit'],bad=collect({k:r for k,r in raw['audit'].items() if k in items},items,a.k,'Check audit')
        report['contract_failures']['audit']=failures+bad; report['metadata']['audit']=metadata(rows['audit']); write()
        if failures or bad: raise ValueError('AUDIT retrieval/contract failures; see report')
        tok=load_tokenizer(a.tokenizer); model=model_factory(); ck=load_weights(model,a.weights,tok); report['checkpoint_epoch']=ck.get('epoch'); report['parameters']=sum(p.numel() for p in model.parameters()); model.to(device)
        report['contract']=contract_checks(model,tok,device,rows['train'],a.seed)
        report['contract']['full_token_label_checks']={name:check_all_tokens(rows[name],tok,a,'Tokens '+name) for name in ('train','validate')}
        # Replay the production validation loop with its fixed RNG and the current checkpoint.
        from types import SimpleNamespace
        replay=phase(model,rows['validate'],tok,device,SimpleNamespace(seed=a.seed,batch=a.batch,epoch=max(1,int(ck.get('epoch',0)))),int(ck.get('epoch',0)),'Replay')
        expected=ck.get('metrics',{}).get('valid')
        matches=None
        if isinstance(expected,dict) and all(k in expected for k in ('loss','accuracy','positions')):
            matches=(expected['positions']==replay['positions'] and abs(expected['loss']-replay['loss'])<=.002 and abs(expected['accuracy']-replay['accuracy'])<=.005)
        report['checkpoint_replay']=dict(stored=expected,recomputed=replay,matches=matches,loss_tolerance=.002,accuracy_tolerance=.005)
        write()
        for name in ('validate','audit'):
            pred=predict(model,tok,device,rows[name],a.batch,play_order,'Policy '+name)
            report['evaluation'][name],individual=evaluate(rows[name],pred)
            report['evaluation'][name]['positions']=individual
            report['evaluation'][name]['by_complexity']={}
            for typ in sorted({str(r['stratum'].get('complexity')) for r in rows[name]}):
                subset=[(r,p) for r,p in zip(rows[name],pred) if str(r['stratum'].get('complexity'))==typ]
                report['evaluation'][name]['by_complexity'][typ]=evaluate([r for r,_ in subset],[p for _,p in subset])[0]
            write()
        report['permutation_sensitivity']=sensitivity(model,tok,device,rows['validate'],a); write()
        report['bratko_kopec']=bratko_probe(model,tok,device,a); write()
        del model
        # Check whether the existing trained model improved over its original seeded initialization, same order.
        torch.manual_seed(a.seed); initial=model_factory().to(device)
        pred=predict(initial,tok,device,rows['validate'],a.batch,play_order,'Epoch0 valid')
        report['initial_model_validate']=evaluate(rows['validate'],pred)[0]; del initial
        report['shallow_cp_rank_probe']=shallow_probe(rows['train'],{'validate':rows['validate'],'audit':rows['audit']}); write()
        eligible=[r for r in rows['train'] if len(r['moves'])>1 and r['target'] is not None and not r['target_bound']]
        if len(eligible)<a.memory_sample: raise ValueError(f'only {len(eligible)} usable nontrivial TRAIN examples for memorization')
        subset=random.Random(a.seed).sample(eligible,a.memory_sample); report['memory_fens']=[r['fen'] for r in subset]
        for name,permute in [('fixed',False),('shuffled',True)]:
            report['memorization'][name]=probe_model(tok,device,subset,a,permute); write()
        report['read_only_verification']={name:digest_file(path)==report['input_sha256'][name] for name,path in paths.items()}
        report['read_only_verification']['checkpoint']=digest_file(a.weights)==report['checkpoint_sha256']
        for name,c in report['cache'].items(): report['read_only_verification'][name+'_cache']=digest_file(c['path'])==c['sha256']
        if not all(report['read_only_verification'].values()): raise ValueError('input or checkpoint changed during diagnostic')
        report['complete']=True
    except (Exception,KeyboardInterrupt) as exc:
        report['error']=str(exc) or type(exc).__name__; print('DIAGNOSTIC ERROR:',report['error'],file=sys.stderr)
    report['decision']=verdict(report); write()
    for name,v in report['evaluation'].items():
        print(name.upper(),json.dumps({k:v[k] for k in ('global_best','available_target','uniform_loss','neural_loss','paired_cp')},ensure_ascii=False))
    for name,v in report['memorization'].items(): print('MEM',name,'steps=',v['steps'],'result=',v['history'][-1],'new_orders=',v['new_permutations_eval'],'passed=',v['passed'])
    if 'bratko_kopec' in report: print('BK',report['bratko_kopec']['overall'], 'tactical',report['bratko_kopec']['tactical'], 'lever',report['bratko_kopec']['lever'])
    print('DECISION',json.dumps(report['decision'],ensure_ascii=False)); print('Report:',out)
    return 0 if report['complete'] else 1

if __name__=='__main__': sys.exit(main())
