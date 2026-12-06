#!/usr/bin/env python3
"""Train a shared residual candidate scorer, reusing existing RAG v0.1.14 caches read-only."""
import argparse, json, math, os, random, sys, time
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
import torch
from RAG_common import ROOT, Progress, positive
from RAG_policy import DEFAULT_TOKENIZER, MAX_K, load_tokenizer, device_for
from RAG_residual import (VERSION, DEFAULT_CHECKPOINTS, model_factory, signature, load_checkpoint,
                          prepare, score_batch, prediction, score_value)
from RAG_diagnose import read_rows, cache_for, collect, metadata, evaluate, digest_file, paired_ci
from RAG_retriever import engine_path
from RAG_audit import compare, exact_score, write_report


def common_args(p):
    p.add_argument('--engine',required=True); p.add_argument('--tokenizer',default=str(DEFAULT_TOKENIZER))
    p.add_argument('--device',default='auto',choices=['auto','cpu','cuda','xpu','mps'])
    p.add_argument('--depth',type=positive,default=8); p.add_argument('--timeout',type=positive,default=10000)
    p.add_argument('--k',type=positive,default=5); p.add_argument('--batch',type=positive,default=4)
    p.add_argument('--seed',type=int,default=42); p.add_argument('--version',action='version',version=VERSION)


def configure(a):
    if a.k>MAX_K: raise ValueError('K must be 1..16')
    a.engine=engine_path(a.engine); a.engine_sha256=digest_file(a.engine)


def read_reused(path,a,explicit,label):
    rows=read_rows(path); cache,info=cache_for(path,rows,a,explicit)
    normalized,failures=collect(rows,cache,a.k,'Check '+label)
    if failures: raise ValueError(f'{label}: {len(failures)} contract failures; first={failures[0]}')
    if any(r['target'] is None for r in normalized): raise ValueError('missing training target')
    if any(not isinstance(r['retriever_depth'],int) or r['retriever_depth']>a.depth for r in normalized):
        raise ValueError('retrieval cache contains incompatible depths')
    if info['provenance']!='exact_trainer_cache_key': print('WARNING: cache settings not cryptographically verified; '+info['provenance'],file=sys.stderr,flush=True)
    print(f'{label}: {len(normalized)} cached positions, {info["provenance"]}; no Teacher/Stockfish calls',flush=True)
    return normalized,info


def target_distribution(row):
    """Soft teacher preference only on complete exact same-depth MultiPV.
    Otherwise retain the old trainer's best-available hard target. Never fabricate CP.
    Return None for unreliable target labels; retain such positions in evaluation.
    """
    moves=row['moves']; target=row['target']; scores=row['scores']
    if target is None or row.get('target_bound') or row.get('contradictions'): return None,'excluded'
    if any(score_value(r) is None for r in row['retrieval']): return None,'unscored_retrieval'
    t=[scores.get(m) for m in moves]
    if all(s is not None and score_value(s) is not None and s.get('analysis')=='multipv' and isinstance(s.get('depth'),int) for s in t) and len({s['depth'] for s in t})==1:
        # For ordinary CP use 50cp temperature. Mate utility has separate bands.
        v=[2*score_value(s) for s in t]; vmax=max(v); w=[math.exp(x-vmax) for x in v]; total=sum(w)
        # Half hard target, half soft distribution; correct exact-best preference retained.
        return [.5*(m==target)+.5*x/total for m,x in zip(moves,w)],'soft_exact'
    return [float(m==target) for m in moves],'hard_partial'


def examples(rows,tok):
    result=[]; bar=Progress('Encode',len(rows))
    for i,r in enumerate(rows,1):
        e=prepare(r['fen'],r['retrieval'],tok); e['target'],e['kind']=target_distribution(r)
        e['hard_target']=r['target']; e['bypass']=any(score_value(c) is None for c in r['retrieval'])
        result.append(e); bar.update(i,i==len(rows))
    return result


def soft_loss(z,e):
    target=torch.tensor(e['target'],dtype=torch.float32,device=z.device)
    return -(target*z.float().log_softmax(0)).sum()


def predict_all(model,rows,encoded,device,batch,label):
    model.eval(); preds=[]; bar=Progress(label,len(rows)); start=time.monotonic()
    with torch.inference_mode():
        for i in range(0,len(rows),batch):
            part=encoded[i:i+batch]; zs,ds=score_batch(model,part,device)
            for e,z,d in zip(part,zs,ds):
                if e['bypass'] or len(e['moves'])==1:
                    z=torch.tensor(e['prior']); d=torch.zeros_like(z)
                pred=prediction(e,z,d); pred['applied']=not e['bypass'] and len(e['moves'])>1
                preds.append(pred)
            bar.update(len(preds),len(preds)==len(rows))
    return preds,(time.monotonic()-start)*1000/len(rows)


def metrics(rows,preds):
    m,individual=evaluate(rows,preds)
    # Fixed denominator for checkpoint selection: all K CP values exact, same Teacher MultiPV depth.
    strict=[]; complete=[]; changes=Counter(); residual=[]; spreads=[]; prior_nll=[]; ranks=Counter(); severe=Counter()
    for r,p in zip(rows,preds):
        first=r['moves'][0]; pick=p['move']; s=r['scores']; best=s[r['best']]
        ranks[p['provider_rank']]+=1; residual.extend(abs(v) for v in p['delta'].values())
        ds=list(p['delta'].values()); spreads.append(max(ds)-min(ds))
        if r['target'] is not None:
            pv=list(p['prior'].values()); mx=max(pv)
            prior_nll.append(mx+math.log(sum(math.exp(v-mx) for v in pv))-p['prior'][r['target']])
        if first!=pick:
            changes['changed']+=1
            changes['rescued_hit']+=int(pick==r['best'] and first!=r['best'])
            changes['lost_hit']+=int(first==r['best'] and pick!=r['best'])
            first_cp=compare(best,s.get(first))['cp_loss']; pick_cp=compare(best,s.get(pick))['cp_loss']
            if first_cp is not None and pick_cp is not None:
                changes['cp_improved']+=int(pick_cp<first_cp); changes['cp_worsened']+=int(pick_cp>first_cp); changes['cp_equal']+=int(pick_cp==first_cp)
        comparisons=[compare(best,s.get(x))['cp_loss'] for x in r['moves']]
        if all(v is not None for v in comparisons):
            pair=(comparisons[r['moves'].index(pick)],comparisons[0]); complete.append(pair)
            vals=[best]+[s[x] for x in r['moves']]
            if all(v.get('analysis')=='multipv' and isinstance(v.get('depth'),int) for v in vals) and len({v['depth'] for v in vals})==1:
                strict.append(pair)
            for name,value in zip(('neural','first'),pair): severe[name]+=int(value>=200)
    def cp(pairs):
        return dict(n=len(pairs),neural=sum(x for x,y in pairs)/len(pairs) if pairs else None,
                    first=sum(y for x,y in pairs)/len(pairs) if pairs else None,delta=paired_ci([x-y for x,y in pairs]))
    m.update(fixed_all_cp=cp(complete),fixed_same_depth_cp=cp(strict),fixed_severe_cp=dict(severe),
             changes=dict(changes),provider_rank=dict(ranks),mean_abs_residual=sum(residual)/len(residual),
             max_abs_residual=max(residual),mean_residual_spread=sum(spreads)/len(spreads),prior_hard_nll=sum(prior_nll)/len(prior_nll) if prior_nll else None,bypassed=sum(not p['applied'] for p in preds))
    for out,p in zip(individual,preds): out.update(provider_rank=p['provider_rank'],prior=p['prior'],delta=p['delta'],logits=p['logits'],applied=p['applied'])
    return m,individual


def show(label,m,loss=None):
    g=m['global_best']; c=m['fixed_same_depth_cp']; ch=m['changes']
    def val(x): return 'N/A' if x is None else f'{x:.2f}'
    print(f'{label} loss={m["neural_loss"]:.7f} hit={g["neural"]:.2%} first={g["first"]:.2%} oracle={g["oracle"]:.2%} '
          f'CPfixed(n={c["n"]})={val(c["neural"])}/{val(c["first"])} changed={ch.get("changed",0)} '
          f'rescued={ch.get("rescued_hit",0)} lost={ch.get("lost_hit",0)} |delta|={m["mean_abs_residual"]:.4f} spread={m["mean_residual_spread"]:.4f}'
          +(f' train_objective={loss:.7f}' if loss is not None else ''),flush=True)


def train_epoch(model,encoded,device,a,e,optimizer,scheduler):
    model.train(); ids=[i for i,x in enumerate(encoded) if x['target'] is not None and len(x['moves'])>1]
    random.Random(a.seed+e).shuffle(ids)
    if not ids: raise ValueError('no eligible nontrivial training positions')
    total=0; loss_sum=0.; grad_sum=0.; updates=0; start=time.monotonic(); last=0.
    # Accumulate by number of positions, including a short final group. No parallel models or retained graphs.
    for offset in range(0,len(ids),a.effective_batch):
        group=ids[offset:offset+a.effective_batch]; optimizer.zero_grad(set_to_none=True)
        for j in range(0,len(group),a.batch):
            part=[encoded[i] for i in group[j:j+a.batch]]; zs,ds=score_batch(model,part,device)
            losses=torch.stack([soft_loss(z,r) for z,r in zip(zs,part)])
            if not torch.isfinite(losses).all(): raise RuntimeError('nonfinite training loss')
            (losses.sum()/len(group)).backward(); loss_sum+=float(losses.detach().sum()); total+=len(part)
            del zs,ds,losses
        norm=torch.nn.utils.clip_grad_norm_(model.parameters(),1.,error_if_nonfinite=True)
        grad_sum+=float(norm); optimizer.step(); scheduler.step(); updates+=1
        now=time.monotonic()
        if now-last>.25 or total==len(ids):
            last=now; f=total/len(ids); eta=int((now-start)*(1-f)/f); fill=int(24*f)
            line=f'{e:03}/{a.epoch:03} Train  [{"▓"*fill+" "*(24-fill)}] {100*f:3.0f}% {total:>10}/{len(ids):<10} loss={loss_sum/total:.7f} [{eta//3600:02}:{eta//60%60:02}]'
            try: print('\r'+line,end='\n' if total==len(ids) else '',file=sys.stderr,flush=True)
            except UnicodeEncodeError: print('\r'+line.replace('▓','#'),end='\n' if total==len(ids) else '',file=sys.stderr,flush=True)
    optimizer.zero_grad(set_to_none=True)
    return dict(loss=loss_sum/total,positions=total,updates=updates,mean_grad_norm=grad_sum/updates)


def save(path,model,tok,epoch,m,provenance):
    tmp=path.with_suffix('.tmp'); torch.save(dict(model_signature=signature(tok),model_state_dict=model.state_dict(),epoch=epoch,metrics=m,provenance=provenance),tmp); os.replace(tmp,path)


def checkpoint_key(m):
    c=m['fixed_same_depth_cp']
    if not c['n']: c=m['fixed_all_cp']
    if not c['n']: raise ValueError('no fixed comparable CP validation positions')
    return (c['neural'],-m['global_best']['neural'],m['neural_loss'])


def permutation_check(model,rows,tok,device,count=32):
    model.eval(); maxerr=0.; matches=0; n=min(count,len(rows))
    with torch.inference_mode():
        for r in rows[:n]:
            a=prepare(r['fen'],r['retrieval'],tok); b=prepare(r['fen'],list(reversed(r['retrieval'])),tok)
            z,d=score_batch(model,[a],device); p=prediction(a,z[0],d[0])
            z,d=score_batch(model,[b],device); q=prediction(b,z[0],d[0])
            maxerr=max(maxerr,max(abs(p['logits'][m]-q['logits'][m]) for m in a['moves']))
            matches+=p['move']==q['move']
    return dict(n=n,max_logit_delta=maxerr,identical_winner=matches,passed=matches==n and maxerr<=.002)


def main():
    p=argparse.ArgumentParser(description=__doc__); common_args(p)
    for name in ('train','validate'): p.add_argument('--'+name,required=True)
    p.add_argument('--audit',help='Optional AUDIT FEN disjointness check, no retrieval'); p.add_argument('--train-cache'); p.add_argument('--validate-cache'); p.add_argument('--checkpoints',default=str(DEFAULT_CHECKPOINTS)); p.add_argument('--weights')
    p.add_argument('--epoch',type=positive,default=10); p.add_argument('--lr',type=float,default=3e-4); p.add_argument('--lrmin',type=float,default=1e-5)
    p.add_argument('--patience',type=positive,default=2); p.add_argument('--effective-batch',type=positive,default=32)
    a=p.parse_args(); configure(a)
    if not 0<a.lrmin<=a.lr or not math.isfinite(a.lr) or a.batch>a.effective_batch: p.error('invalid LR/batch')
    device=device_for(a.device); tok=load_tokenizer(a.tokenizer)
    tr,tc=read_reused(a.train,a,a.train_cache,'train'); va,vc=read_reused(a.validate,a,a.validate_cache,'validate')
    if {r['fen'] for r in tr}&{r['fen'] for r in va}: raise ValueError('TRAIN/VALIDATE overlap')
    if a.audit:
        au=read_rows(a.audit)
        if set(au)&({r['fen'] for r in tr}|{r['fen'] for r in va}): raise ValueError('AUDIT FEN overlap')
        del au
    provenance=dict(train=tc,validate=vc,train_sha256=digest_file(a.train),validate_sha256=digest_file(a.validate),audit_sha256=digest_file(a.audit) if a.audit else None,settings=vars(a).copy())
    te=examples(tr,tok); ve=examples(va,tok)
    counts=Counter(e['kind'] for e in te); print('Training labels '+json.dumps(counts),flush=True)
    torch.manual_seed(a.seed); model=load_checkpoint(a.weights,tok)[0] if a.weights else model_factory(); model.to(device)
    dest=Path(a.checkpoints).resolve()
    if dest==(ROOT/'assets/checkpoints/rag').resolve(): raise ValueError('refusing to write legacy checkpoint directory')
    dest.mkdir(parents=True,exist_ok=True)
    if (dest/'best.pt').exists() and not a.weights: raise ValueError('residual best.pt already exists; use --weights or new directory')
    eligible=sum(e['target'] is not None and len(e['moves'])>1 for e in te)
    if not eligible: raise ValueError('no eligible training data')
    optimizer=torch.optim.AdamW(model.parameters(),lr=a.lr,betas=(.9,.95),weight_decay=.1)
    scheduler=torch.optim.lr_scheduler.CosineAnnealingLR(optimizer,T_max=math.ceil(eligible/a.effective_batch)*a.epoch,eta_min=a.lrmin)
    log=ROOT/'data'/f'RAG_residual_train_{time.time_ns()}.jsonl'; log.parent.mkdir(parents=True,exist_ok=True)
    best=None; best_epoch=None; stale=0
    print(f'MiniMind-RAG residual {VERSION} device={device} params={sum(p.numel() for p in model.parameters()):,} microbatch={a.batch} effective={a.effective_batch}',flush=True)
    with log.open('x',encoding='utf-8') as f:
        for e in range(a.epoch+1):
            t=train_epoch(model,te,device,a,e,optimizer,scheduler) if e else None
            tp,ms=predict_all(model,tr,te,device,a.batch,'Verif'); tm,_=metrics(tr,tp); del tp
            vp,vms=predict_all(model,va,ve,device,a.batch,'Valid'); vm,_=metrics(va,vp); del vp
            show(f'{e:03}/{a.epoch:03} Verif',tm,t['loss'] if t else None); show(f'{e:03}/{a.epoch:03} Valid',vm)
            perm=permutation_check(model,va,tok,device); print('Permutation '+json.dumps(perm),flush=True)
            if not perm['passed']: raise RuntimeError('candidate permutation contract failed')
            record=dict(epoch=e,train=t,verif=tm,valid=vm,permutation=perm,lr=optimizer.param_groups[0]['lr'],verif_ms=ms,valid_ms=vms,label_counts=dict(counts))
            if e==0:
                if not a.weights and (vm['changes'].get('changed',0) or tm['changes'].get('changed',0)): raise RuntimeError('zero residual does not reproduce Rank 1')
                save(dest/'initial.pt',model,tok,e,record,provenance)
            else:
                key=checkpoint_key(vm)
                if best is None or key<best:
                    best=key; best_epoch=e; stale=0; save(dest/'best.pt',model,tok,e,record,provenance)
                else: stale+=1
                save(dest/'last.pt',model,tok,e,record,provenance)
            record.update(best_epoch=best_epoch,selection_key=best,patience=stale)
            f.write(json.dumps(record,allow_nan=False)+'\n'); f.flush(); os.fsync(f.fileno())
            print(f'Best trained epoch={best_epoch} patience={stale}/{a.patience} log={log}',flush=True)
            if stale>=a.patience: break
    print(f'Best trained checkpoint: {dest/"best.pt"}; not a deployment approval.',flush=True)

if __name__=='__main__':
    try: main()
    except KeyboardInterrupt: sys.exit(130)
    except Exception as exc: print('ERROR: '+str(exc),file=sys.stderr); sys.exit(1)
