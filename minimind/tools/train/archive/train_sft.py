#!/usr/bin/env python3
"""Positional full SFT from GMAIL002/GMAIL003: 768 x 12, 100-token vocabulary."""
import argparse
import hashlib
import json
import math
import os
import random
import time
from array import array
from pathlib import Path

from chess_sft import (VERSION, CONFIG, DEFAULT_TOKENIZER, fields, encode_example,
                       load_tokenizer, model_factory, model_signature, load_weights,
                       board_from_expanded, greedy_move, rank_legal)

def parser():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--in',dest='src',required=True); p.add_argument('--out',required=True)
    p.add_argument('--tokenizer',default=str(DEFAULT_TOKENIZER))
    p.add_argument('--subset',type=int,default=100000,help='maximum number of randomly sampled JSONL records (without replacement)')
    p.add_argument('--subset-seed',type=int,default=None,help='sampling seed; defaults to --seed, independent of FEN split')
    p.add_argument('--validation',type=float,default=20); p.add_argument('--epoch',type=int,default=10)
    p.add_argument('--lr',type=float,default=3e-4); p.add_argument('--lrmin',type=float,default=1e-5)
    p.add_argument('--batch',type=int,default=32); p.add_argument('--accumulation',type=int,default=4)
    p.add_argument('--eval-sample',type=int,default=128,help='fixed validation sample for actual autoregressive and legal ranking metrics; 0 disables')
    p.add_argument('--seed',type=int,default=42); p.add_argument('--device',default='auto')
    p.add_argument('--version',action='version',version=VERSION)
    mode=p.add_mutually_exclusive_group(); mode.add_argument('--weights'); mode.add_argument('--resume'); mode.add_argument('--clean',action='store_true')
    return p

def index_split(path,pct,seed,subset=100000,subset_seed=None):
    """Uniform reservoir sample of records, then stable FEN-hash split.

    Memory O(subset); scan and validate the entire source and hash its bytes.
    Sample and evaluation order are deterministic for the same file/seed/limit.
    Identical expanded FENs always belong to the same partition, even across
    different subsets with the same seed and validation percentage.
    """
    if subset < 1 or not 0 < pct < 100:
        raise ValueError('subset must be positive and validation between 0 and 100')
    if not Path(path).is_file():
        raise FileNotFoundError(f'SFT JSONL not found: {path}')
    digest=hashlib.sha256(); reservoir=array('Q'); cutoff=int(2**64*pct/100)
    subset_seed=seed if subset_seed is None else subset_seed
    rng=random.Random(subset_seed); salt=str(seed).encode()+b'\0'
    with open(path,'rb') as f:
        line_no=0
        while True:
            offset=f.tell(); line=f.readline()
            if not line: break
            line_no+=1; digest.update(line)
            try: fields(json.loads(line))
            except (ValueError,KeyError,TypeError,IndexError) as e: raise ValueError(f'JSONL line {line_no}: {e}') from e
            if len(reservoir)<subset:
                reservoir.append(offset)
            else:
                j=rng.randrange(line_no)
                if j<subset: reservoir[j]=offset
            if line_no%1000000==0: print(f'Indexed {line_no:,} positions | selected={len(reservoir):,}',flush=True)
        # Shuffle even if the file contains fewer records than requested.
        rng.shuffle(reservoir)
        train=array('Q'); val=array('Q')
        for offset in reservoir:
            f.seek(offset); fen,_=fields(json.loads(f.readline()))
            key=int.from_bytes(hashlib.blake2b(salt+fen.encode(),digest_size=8).digest(),'big')
            (val if key<cutoff else train).append(offset)
    print(f'Dataset positions={line_no:,} | requested subset={subset:,} | selected={len(reservoir):,} | subset_seed={subset_seed} | split_seed={seed}',flush=True)
    if not train or not val: raise ValueError('Empty TRAIN or VALID split: need more distinct positions, a larger subset or another validation seed')
    return train,val,digest.hexdigest()

class Indexed:
    def __init__(self,path,offsets,tok): self.path=path; self.offsets=offsets; self.tok=tok; self.file=None
    def __len__(self): return len(self.offsets)
    def record(self,i):
        if self.file is None: self.file=open(self.path,'rb')
        self.file.seek(self.offsets[i]); return fields(json.loads(self.file.readline()))
    def __getitem__(self,i):
        import torch
        ids,labels=encode_example(self.tok,*self.record(i))
        return torch.tensor(ids,dtype=torch.long),torch.tensor(labels,dtype=torch.long)
    def close(self):
        if self.file is not None: self.file.close(); self.file=None

def collate(batch):
    from torch.nn.utils.rnn import pad_sequence
    xs,ys=zip(*batch)
    return pad_sequence(xs,batch_first=True,padding_value=3),pad_sequence(ys,batch_first=True,padding_value=-100)

def lr_at(step,total,lr,lrmin):
    return lr if total<=1 else lrmin+(lr-lrmin)*.5*(1+math.cos(math.pi*min(step,total-1)/(total-1)))

def phase(model,loader,device,ep,epochs,name,optimizer=None,accum=1,schedule=None,step=0):
    import torch
    from common import Progress
    training=optimizer is not None; model.train(training)
    loss_sum=0.; tokens=correct=positions=exact=group_tokens=0
    progress=Progress(f'{ep:03d}/{epochs:03d} {name}',len(loader.dataset))
    if training: optimizer.zero_grad(set_to_none=True)
    with torch.set_grad_enabled(training):
        for j,(x,y) in enumerate(loader,1):
            n=int((y[:,1:]!=-100).sum()); x,y=x.to(device),y.to(device)
            # Right padding is invisible to preceding causal tokens; padding labels ignored.
            out=model(input_ids=x,labels=y,use_cache=False); loss=out.loss
            value=float(loss.detach());
            if not math.isfinite(value): raise RuntimeError(f'Nonfinite loss {name}')
            if training:
                # Sum gradients, then normalize by actual number of target tokens per update.
                (loss*n).backward(); group_tokens+=n
                if j%accum==0 or j==len(loader):
                    for param in model.parameters():
                        if param.grad is not None: param.grad.div_(group_tokens)
                    torch.nn.utils.clip_grad_norm_(model.parameters(),1.0,error_if_nonfinite=True)
                    for group in optimizer.param_groups: group['lr']=schedule(step)
                    optimizer.step(); optimizer.zero_grad(set_to_none=True); step+=1; group_tokens=0
            with torch.no_grad():
                labels=y[:,1:]; mask=labels!=-100; hits=out.logits[:,:-1].argmax(-1)==labels
                correct+=int((hits&mask).sum()); exact+=int((hits|~mask).all(1).sum())
            tokens+=n; loss_sum+=value*n; positions+=x.size(0)
            progress.show(positions,f'loss={loss_sum/tokens:10.6f} acc={correct/tokens:6.2%}')
    return {'loss':loss_sum/tokens,'token_accuracy':correct/tokens,'teacher_forced_exact':exact/positions,'ppl':math.exp(loss_sum/tokens)},step

def evaluate_sample(model,tok,dataset,device,count,seed):
    if not count: return {}
    model.eval(); n=min(count,len(dataset)); ids=random.Random(seed).sample(range(len(dataset)),n)
    greedy=legal=top1=top3=top5=0
    for i in ids:
        fen,expected=dataset.record(i); board=board_from_expanded(fen)
        choices=list(board.legal_moves)
        if expected not in {m.uci() for m in choices}: raise ValueError(f'Illegal validation label {expected} for {fen}')
        answer=greedy_move(model,tok,fen,device)
        greedy+=int(answer==expected); legal+=int(answer in {m.uci() for m in choices})
        ranked,_=rank_legal(model,tok,board,choices,device); predicted=[m.uci() for m,_ in ranked]
        top1+=int(expected in predicted[:1]); top3+=int(expected in predicted[:3]); top5+=int(expected in predicted[:5])
    return {'n':n,'move_accuracy':greedy/n,'legal_accuracy':legal/n,'top1':top1/n,'top3':top3/n,'top5':top5/n}

def report_sample(metrics):
    if metrics: print('SAMPLE | '+ ' '.join(f'{k}={v:.2%}' if k!='n' else f'n={v}' for k,v in metrics.items()),flush=True)

def save(obj,path):
    import torch
    temp=path.with_suffix(path.suffix+'.tmp'); torch.save(obj,temp); os.replace(temp,path)

def snapshot(model): return {k:v.detach().cpu().clone() for k,v in model.state_dict().items()}

def rng_state(device):
    import torch
    state={'cpu':torch.get_rng_state(),'python':random.getstate()}
    if device.type in ('cuda','xpu'): state['accelerator']=getattr(torch,device.type).get_rng_state(device)
    elif device.type=='mps': state['accelerator']=torch.mps.get_rng_state()
    return state

def restore_rng(state,device):
    import torch
    torch.set_rng_state(state['cpu']); random.setstate(state['python'])
    if device.type in ('cuda','xpu'): getattr(torch,device.type).set_rng_state(state['accelerator'],device)
    elif device.type=='mps': torch.mps.set_rng_state(state['accelerator'])

def main():
    p=parser(); a=p.parse_args()
    if not (0<a.validation<100 and 1<=a.epoch<=10 and a.batch>=1 and a.accumulation>=1 and a.eval_sample>=0 and a.subset>=1 and 0<a.lrmin<=a.lr and math.isfinite(a.lr)): p.error('invalid validation, epoch (1..10), batch, accumulation, subset, sample or learning rates')
    import torch
    from torch.utils.data import DataLoader
    from common import device_for
    out=Path(a.out).resolve(); out.mkdir(parents=True,exist_ok=True)
    existing=sorted({f for pattern in ('epoch_*.pt','ckpt_*.pt','best.pt','epoch_*.pt.tmp','ckpt_*.pt.tmp','best.pt.tmp') for f in out.glob(pattern) if f.is_file()})
    source=Path(a.weights or a.resume).resolve() if a.weights or a.resume else None
    if not source and not a.clean:
        if (out/'best.pt').is_file(): source=out/'best.pt'
        else: p.error('No SFT best.pt: specify --weights, --resume, or explicitly --clean')
    if source and not source.is_file(): p.error(f'weights not found: {source}')
    if a.resume and source.parent!=out: p.error('--resume must reference a checkpoint within --out')
    if Path(a.src).resolve() in existing: p.error('dataset conflicts with checkpoint path')
    random.seed(a.seed); torch.manual_seed(a.seed); device=device_for(a.device)
    tok=load_tokenizer(a.tokenizer); sig=model_signature(tok)
    print('Indexing dataset, sampling random subset and splitting by FEN hash...',flush=True)
    tr,va,digest=index_split(a.src,a.validation,a.seed,a.subset,a.subset_seed)
    print(f'Positions TRAIN={len(tr):,} VALID={len(va):,} ({len(va)/(len(tr)+len(va)):.2%})',flush=True)
    train_ds=Indexed(a.src,tr,tok); val_ds=Indexed(a.src,va,tok)
    generator=torch.Generator().manual_seed(a.seed)
    def loader(ds,shuffle): return DataLoader(ds,batch_size=a.batch,shuffle=shuffle,collate_fn=collate,num_workers=0,generator=generator if shuffle else torch.Generator().manual_seed(a.seed))
    training=loader(train_ds,True); verification=loader(train_ds,False); validation=loader(val_ds,False)
    updates=math.ceil(len(training)/a.accumulation); total=updates*a.epoch
    config={'dataset_sha256':digest,'subset':a.subset,'subset_selected':len(tr)+len(va),'sampling_algorithm':'reservoir-v1','subset_seed':a.seed if a.subset_seed is None else a.subset_seed,'validation':a.validation,'batch':a.batch,'accumulation':a.accumulation,'seed':a.seed,'epoch':a.epoch,'lr':a.lr,'lrmin':a.lrmin,'device':str(device),'eval_sample':a.eval_sample,'updates_per_epoch':updates,'model_signature':sig}
    model=model_factory().to(device); opt=torch.optim.AdamW(model.parameters(),lr=a.lr,betas=(.9,.95),weight_decay=.1)
    print(f'MiniMind {VERSION} | SFT | device={device} | FP32 | vocab={len(tok)} | params={sum(p.numel() for p in model.parameters()):,}',flush=True)
    start=1; step=0; best_epoch=0; best=math.inf
    if source:
        ck=load_weights(model,source,tok); print(f'INITIAL | weights={source}',flush=True)
        if a.resume:
            if ck.get('run_config')!=config: p.error('resume requires identical dataset, subset, tokenizer, device and schedule (legacy full-dataset checkpoints require --weights for a new cycle)')
            ep=ck['epoch']; step=ck['global_step']
            if not 1<=ep<=a.epoch or step!=ep*updates: p.error('invalid checkpoint epoch or global step')
            if any(f.name.startswith('epoch_') and f.suffix=='.pt' and f.stem[6:].isdigit() and int(f.stem[6:])>ep for f in existing): p.error('resume from latest checkpoint only')
            opt.load_state_dict(ck['optimizer_state_dict']); generator.set_state(ck['loader_rng']); restore_rng(ck['rng'],device)
            best=ck['best_loss']; best_epoch=ck['best_epoch']; best_state=ck['best_state']; start=ep+1
        del ck
    def save_best(): save({'version':VERSION,'model_signature':sig,'model_state_dict':best_state,'epoch':best_epoch,'loss':best},out/'best.pt')
    try:
        if not a.resume:
            v,_=phase(model,verification,device,0,a.epoch,'VERIF'); w,_=phase(model,validation,device,0,a.epoch,'VALID')
            report_sample(evaluate_sample(model,tok,val_ds,device,a.eval_sample,a.seed))
            best=w['loss']; best_state=snapshot(model)
            # Archive previous active files, even on --clean. Never destroy older models.
            if existing:
                archive=out/'history'/str(time.time_ns()); archive.mkdir(parents=True)
                for f in existing: f.rename(archive/f.name)
                print(f'Previous checkpoints preserved: {archive}',flush=True)
            save_best(); print(f'BASE | VERIF={v["loss"]:.6f} VALID={best:.6f} | BEST epoch=000',flush=True)
        else:
            save_best(); print(f'RESUME epoch={start-1} | BEST={best_epoch} loss={best:.6f}',flush=True)
        for ep in range(start,a.epoch+1):
            t,step=phase(model,training,device,ep,a.epoch,'TRAIN',opt,a.accumulation,lambda s:lr_at(s,total,a.lr,a.lrmin),step)
            v,_=phase(model,verification,device,ep,a.epoch,'VERIF'); w,_=phase(model,validation,device,ep,a.epoch,'VALID')
            sample=evaluate_sample(model,tok,val_ds,device,a.eval_sample,a.seed); report_sample(sample)
            if w['loss']<best: best=w['loss']; best_epoch=ep; best_state=snapshot(model)
            ck={'version':VERSION,'model_signature':sig,'epoch':ep,'global_step':step,'model_state_dict':model.state_dict(),'optimizer_state_dict':opt.state_dict(),'run_config':config,'loader_rng':generator.get_state(),'rng':rng_state(device),'best_loss':best,'best_epoch':best_epoch,'best_state':best_state,'train':t,'verif':v,'valid':w,'sample':sample}
            save(ck,out/f'epoch_{ep:04d}.pt'); save_best(); del ck
            print(f'EPOCH {ep:03d} | lr={opt.param_groups[0]["lr"]:.8g} | TRAIN={t["loss"]:.6f} VERIF={v["loss"]:.6f} VALID={w["loss"]:.6f} PPL={w["ppl"]:.3f} token={w["token_accuracy"]:.2%} TF-exact={w["teacher_forced_exact"]:.2%} | BEST epoch={best_epoch:03d} loss={best:.6f}',flush=True)
    finally: train_ds.close(); val_ds.close()
if __name__=='__main__': main()
