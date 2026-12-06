"""Train MiniMind-RAG on independent shallow retrieval and deep teacher labels."""
import argparse
import hashlib
import json
import math
import os
import random
import sys
import time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from RAG_common import ROOT,fen_key,positive,records,Progress
from RAG_retriever import StockfishRetriever,parse_board,engine_path
from RAG_policy import VERSION,DEFAULT_TOKENIZER,MAX_K,load_tokenizer,model_factory,signature,load_weights,device_for,prefix_ids,masked_logits


def score_key(row):
    if row.get('mate') is not None:
        m=row['mate']
        return (2,-m) if m>0 else (0,abs(m))
    if row.get('cp') is None: raise ValueError('missing teacher score')
    return (1,row['cp'])


def teacher_target(teacher,moves,extra=()):
    if teacher.get('perspective')!='side_to_move': raise ValueError('invalid teacher POV')
    best=teacher['best_move']
    if best in moves: return best
    scores={r['move']:r for r in [*teacher['candidates'],*extra]}
    if any(m not in scores for m in moves): raise ValueError('missing teacher candidate score')
    return max(moves,key=lambda m:score_key(scores[m]))


def read_set(path):
    result={}
    for key,row in records(path):
        if key in result: raise ValueError(f'duplicate FEN in {path}')
        t=row.get('teacher')
        if not isinstance(t,dict) or t.get('perspective')!='side_to_move' or t.get('turn')!=key.split()[1] or not t.get('best_move') or not t.get('candidates'):
            raise ValueError(f'{path}: missing/invalid teacher; run RAG_teach.py')
        result[key]=row
    if not result: raise ValueError(f'empty dataset: {path}')
    return result


def digest_file(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()


def enrich(rows,a,cache_path):
    # Cache retrieval separately from teacher supervision; never expose teacher scores to model.
    cache={}
    if cache_path.exists():
        with open(cache_path,'rb+') as f:
            while True:
                pos=f.tell(); line=f.readline()
                if not line: break
                if not line.endswith(b'\n'): f.truncate(pos); break
                item=json.loads(line); cache[item['fen']]=item
    result=[]; bar=Progress('Retrieve',len(rows)); covered=0
    teachers={}
    try:
        with StockfishRetriever(a.engine,a.depth,a.timeout) as ret, open(cache_path,'a',encoding='utf-8',newline='\n') as out:
            for i,(key,row) in enumerate(rows.items(),1):
                t=row['teacher']; board=parse_board(row.get('fen',key))
                if key in cache: item=cache[key]
                else:
                    candidates=ret.analyse(board,a.k); moves=[r['move'] for r in candidates]
                    if len(moves)!=min(a.k,board.legal_moves.count()): raise RuntimeError('incomplete retriever MultiPV')
                    extra=[]; known={r['move'] for r in t['candidates']}
                    if t['best_move'] not in moves:
                        settings=(int(t['requested_depth']),int(t['timeout_ms']))
                        missing=[m for m in moves if m not in known]
                        if missing:
                            import chess
                            if settings not in teachers: teachers[settings]=StockfishRetriever(a.engine,*settings)
                            for m in missing:
                                values=teachers[settings].analyse(board,1,[chess.Move.from_uci(m)])
                                if not values or values[0]['move']!=m: raise RuntimeError(f'missing teacher score for {m}')
                                extra+=values
                    target=teacher_target(t,moves,extra)
                    item=dict(fen=key,moves=moves,target=target,retrieval=candidates,teacher_extra=extra,covered=t['best_move'] in moves)
                    out.write(json.dumps(item,allow_nan=False)+'\n'); out.flush(); os.fsync(out.fileno())
                if not item['moves'] or item['target'] not in item['moves'] or any(m not in {x.uci() for x in board.legal_moves} for m in item['moves']): raise ValueError('invalid cached candidates')
                result.append(item); covered+=int(item['covered']); bar.update(i)
    finally:
        for teacher in teachers.values(): teacher.close()
    bar.update(len(rows),True)
    print(f'Retrieval teacher coverage={covered}/{len(rows)} ({covered/len(rows):.2%})',file=sys.stderr)
    return result


def batchify(items,tok,rng,device):
    import torch
    seq=[]; targets=[]; counts=[]
    for row in items:
        moves=list(row['moves']); rng.shuffle(moves)
        seq.append(prefix_ids(tok,row['fen'],moves)); targets.append(moves.index(row['target'])); counts.append(len(moves))
    lengths=[len(x) for x in seq]; n=max(lengths)
    x=torch.tensor([s+[3]*(n-len(s)) for s in seq],device=device)
    mask=torch.tensor([[1]*len(s)+[0]*(n-len(s)) for s in seq],device=device)
    return x,mask,torch.tensor(lengths,device=device),torch.tensor(counts,device=device),torch.tensor(targets,device=device)


def phase(model,rows,tok,device,a,epoch,label,optimizer=None,scheduler=None):
    import torch
    training=optimizer is not None; model.train(training)
    # Fixed permutations for evaluation; fresh permutations and position order for TRAIN.
    rng=random.Random(a.seed+epoch if training else a.seed+9001)
    order=list(rows)
    if training: rng.shuffle(order)
    start=time.monotonic(); total=correct=0; loss_sum=0.; last=0.
    with torch.set_grad_enabled(training):
        for offset in range(0,len(order),a.batch):
            x,mask,lengths,counts,y=batchify(order[offset:offset+a.batch],tok,rng,device)
            if training: optimizer.zero_grad(set_to_none=True)
            logits=masked_logits(model,x,mask,lengths,counts)
            loss=torch.nn.functional.cross_entropy(logits,y)
            if not torch.isfinite(loss): raise RuntimeError('non-finite loss')
            if training:
                loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(),1.); optimizer.step(); scheduler.step()
            n=len(y); total+=n; loss_sum+=float(loss.detach())*n; correct+=int((logits.argmax(-1)==y).sum())
            now=time.monotonic()
            if now-last>=.25 or total==len(order):
                last=now; f=total/len(order); eta=(now-start)*(1-f)/f; bar='▓'*int(24*f)+' '*(24-int(24*f))
                text=f'{epoch:03}/{a.epoch:03} {label:<6} [{bar}] {f*100:3.0f}% {total:>10}/{len(order):<10} loss={loss_sum/total:.7f} [{int(eta)//3600:02}:{int(eta)//60%60:02}]'
                try: print('\r'+text,end='\n' if total==len(order) else '',file=sys.stderr,flush=True)
                except UnicodeEncodeError: print('\r'+text.replace('▓','#'),end='\n' if total==len(order) else '',file=sys.stderr,flush=True)
    return dict(loss=loss_sum/total,accuracy=correct/total,positions=total)


def save(path,model,tok,epoch,metrics):
    import torch
    temp=path.with_suffix('.tmp'); torch.save(dict(model_signature=signature(tok),model_state_dict=model.state_dict(),epoch=epoch,metrics=metrics),temp); os.replace(temp,path)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('train','validate','engine','checkpoints'): p.add_argument('--'+name,required=True)
    p.add_argument('--weights'); p.add_argument('--tokenizer',default=str(DEFAULT_TOKENIZER)); p.add_argument('--epoch',type=positive,default=10); p.add_argument('--lr',type=float,default=3e-4); p.add_argument('--lrmin',type=float,default=1e-5); p.add_argument('--patience',type=positive,default=2); p.add_argument('--depth',type=positive,default=8); p.add_argument('--timeout',type=positive,default=10000); p.add_argument('--k',type=positive,default=5); p.add_argument('--batch',type=positive,default=32); p.add_argument('--seed',type=int,default=42); p.add_argument('--device',choices=['auto','cpu','cuda','xpu','mps'],default='auto'); p.add_argument('--version',action='version',version=VERSION)
    a=p.parse_args()
    if not (math.isfinite(a.lr) and math.isfinite(a.lrmin) and 0<a.lrmin<=a.lr) or a.k>MAX_K: p.error('invalid LR or K (max 16)')
    import torch
    a.engine=engine_path(a.engine); device=device_for(a.device); tok=load_tokenizer(a.tokenizer)
    train=read_set(a.train); valid=read_set(a.validate)
    if train.keys() & valid.keys(): raise ValueError('TRAIN/VALIDATE FEN overlap')
    data=ROOT/'data'; data.mkdir(parents=True,exist_ok=True)
    def cache(path):
        key=hashlib.sha256(json.dumps([digest_file(path),a.engine,digest_file(a.engine),a.depth,a.timeout,a.k,VERSION]).encode()).hexdigest()[:24]
        return data/f'RAG_retrieval_{key}.jsonl'
    torch.manual_seed(a.seed)
    model=model_factory()
    if a.weights: load_weights(model,a.weights,tok)
    dest=Path(a.checkpoints).resolve(); dest.mkdir(parents=True,exist_ok=True)
    if (dest/'best.pt').exists() and not a.weights: raise ValueError('checkpoint directory already has best.pt; specify --weights or a new directory')
    train=enrich(train,a,cache(a.train)); valid=enrich(valid,a,cache(a.validate))
    model.to(device); optimizer=torch.optim.AdamW(model.parameters(),lr=a.lr,betas=(.9,.95),weight_decay=.1)
    scheduler=torch.optim.lr_scheduler.CosineAnnealingLR(optimizer,T_max=math.ceil(len(train)/a.batch)*a.epoch,eta_min=a.lrmin)
    run_id=time.time_ns(); log=data/f'RAG_train_{run_id}.jsonl'; best=float('inf'); best_epoch=0; stale=0
    print(f'MiniMind-RAG {VERSION} | device={device} | params={sum(p.numel() for p in model.parameters()):,}',file=sys.stderr)
    with open(log,'x',encoding='utf-8') as f:
        for e in range(a.epoch+1):
            tr=phase(model,train,tok,device,a,e,'Train',optimizer,scheduler) if e else None
            ve=phase(model,train,tok,device,a,e,'Verif'); va=phase(model,valid,tok,device,a,e,'Valid')
            metrics=dict(epoch=e,train=tr,verif=ve,valid=va,lr=optimizer.param_groups[0]['lr'])
            if va['loss']<best:
                best=va['loss']; best_epoch=e; stale=0; save(dest/'best.pt',model,tok,e,metrics)
            else: stale+=1
            save(dest/'last.pt',model,tok,e,metrics)
            metrics.update(best_epoch=best_epoch,best_loss=best); f.write(json.dumps(metrics)+'\n'); f.flush(); os.fsync(f.fileno())
            print(f'              Best Epoch={best_epoch:04} VALID={best:.7f} acc={va["accuracy"]:.2%} lr={metrics["lr"]:.8g} patience={stale}/{a.patience}',file=sys.stderr)
            if stale>=a.patience: break
    print(f'Log: {log} | best: {dest/"best.pt"}',file=sys.stderr)

if __name__=='__main__':
    try: main()
    except KeyboardInterrupt: print('\nCancelled; retrieval cache and completed checkpoints preserved.',file=sys.stderr); sys.exit(130)
    except Exception as e: print(f'ERROR: {e}',file=sys.stderr); sys.exit(1)
