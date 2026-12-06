import argparse,json,math,random,os,hashlib,time
from array import array
from pathlib import Path
import torch
from torch.utils.data import Dataset,DataLoader
from torch.nn.utils.rnn import pad_sequence
from common import ChessTokenizer,model_factory,device_for,Progress

VERSION="0.1.2"

class Indexed(Dataset):
    def __init__(self,path,offsets): self.path=path; self.offsets=offsets
    def __len__(self): return len(self.offsets)
    def __getitem__(self,i):
        with open(self.path,'rb') as f:
            f.seek(self.offsets[i]); t=json.loads(f.readline())['tokens']
        return torch.tensor(t[:512],dtype=torch.long)

def index_split(path,pct,seed):
    offsets=array('Q'); lengths=array('I'); vocab=ChessTokenizer().vocab_size
    with open(path,'rb') as f:
        while True:
            off=f.tell(); line=f.readline()
            if not line: break
            if not line.strip(): continue
            t=json.loads(line)['tokens']
            if len(t)<3 or t[0]!=1 or t[-1]!=2 or any(type(v)!=int or not 3<=v<vocab for v in t[1:-1]): raise ValueError(f'Invalid tokens at byte {off}')
            offsets.append(off); lengths.append(len(t)-2)
    if len(offsets)<2: raise ValueError('Need at least two games')
    ids=list(range(len(offsets))); random.Random(seed).shuffle(ids)
    target=sum(lengths)*pct/100; val=array('Q'); train=array('Q'); count=0
    for j,i in enumerate(ids):
        if j<len(ids)-1 and (not val or count<target): val.append(offsets[i]); count+=lengths[i]
        else: train.append(offsets[i])
    print(f'Games TRAIN={len(train):,} VALID={len(val):,}; validation moves={count:,}/{sum(lengths):,} ({100*count/sum(lengths):.3f}%)')
    return train,val

def collate(batch): return pad_sequence(batch,batch_first=True,padding_value=0),pad_sequence(batch,batch_first=True,padding_value=-100)

def phase(model,loader,device,epoch,epochs,name,optimizer=None):
    training=optimizer is not None; model.train(training); loss_sum=0.; tokens=games=0; progress=Progress(f'{epoch:03d}/{epochs:03d} {name}',len(loader.dataset))
    with torch.set_grad_enabled(training):
        for x,y in loader:
            n=int((y[:,1:]!=-100).sum()); x,y=x.to(device),y.to(device)
            if training: optimizer.zero_grad(set_to_none=True)
            loss=model(input_ids=x,labels=y).loss
            value=loss.item()
            if not math.isfinite(value): raise RuntimeError(f'Nonfinite loss {name}')
            if training:
                loss.backward(); torch.nn.utils.clip_grad_norm_(model.parameters(),1.0); optimizer.step()
            loss_sum+=value*n; tokens+=n; games+=x.shape[0]; progress.show(games,f'loss={loss_sum/tokens:10.6f}')
    return loss_sum/tokens

def save(obj,path):
    tmp=path.with_suffix('.pt.tmp'); torch.save(obj,tmp); os.replace(tmp,path)

def fingerprint(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for block in iter(lambda:f.read(4*1024*1024),b''): h.update(block)
    return h.hexdigest()

def checkpoint_files(out):
    return sorted({f for pattern in ('epoch_*.pt','ckpt_*.pt','best.pt','epoch_*.pt.tmp','ckpt_*.pt.tmp','best.pt.tmp') for f in out.glob(pattern) if f.is_file()})

def snapshot(model):
    return {k:v.detach().cpu().clone() for k,v in model.state_dict().items()}

def rng_state(device):
    state={'cpu':torch.get_rng_state(),'python':random.getstate()}
    if device.type in ('cuda','xpu'):
        state['accelerator']=getattr(torch,device.type).get_rng_state(device)
    elif device.type=='mps': state['accelerator']=torch.mps.get_rng_state()
    return state

def restore_rng(state,device):
    torch.set_rng_state(state['cpu']); random.setstate(state['python'])
    if device.type in ('cuda','xpu'): getattr(torch,device.type).set_rng_state(state['accelerator'],device)
    elif device.type=='mps': torch.mps.set_rng_state(state['accelerator'])

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--in',dest='src',required=True); p.add_argument('--out',required=True)
    p.add_argument('--validation',type=float,default=20); p.add_argument('--epoch',type=int,default=3)
    p.add_argument('--lr',type=float,default=5e-4); p.add_argument('--lrmin',type=float,default=1e-5)
    p.add_argument('--batch',type=int,default=32); p.add_argument('--seed',type=int,default=42)
    p.add_argument('--device',default='auto'); p.add_argument('--version',action='version',version=VERSION)
    mode=p.add_mutually_exclusive_group(); mode.add_argument('--weights'); mode.add_argument('--resume'); mode.add_argument('--clean',action='store_true')
    a=p.parse_args()
    if not (0<a.validation<100 and a.epoch>=1 and a.batch>=1 and 0<a.lrmin<=a.lr): p.error('Invalid validation, epoch, batch or learning rates')
    out=Path(a.out).resolve(); out.mkdir(parents=True,exist_ok=True)
    existing=checkpoint_files(out)
    source=Path(a.weights or a.resume).resolve() if (a.weights or a.resume) else None
    if not source and not a.clean:
        if (out/'best.pt').is_file(): source=out/'best.pt'
        elif existing: p.error('Checkpoints exist without best.pt: specify --resume or --weights, or explicitly --clean')
        else: p.error('No previous weights: specify --weights or explicitly --clean to start from scratch')
    if source and not source.is_file(): p.error(f'Weights not found: {source}')
    if a.clean and Path(a.src).resolve() in [f.resolve() for f in existing]: p.error('Input dataset conflicts with checkpoint cleanup')
    if a.resume and source.parent!=out: p.error('--resume must reference a checkpoint in --out')
    random.seed(a.seed); torch.manual_seed(a.seed); device=device_for(a.device)
    print('Indexing and fingerprinting dataset...',flush=True)
    digest=fingerprint(a.src); tr,va=index_split(a.src,a.validation,a.seed)
    config={'dataset_sha256':digest,'validation':a.validation,'batch':a.batch,'seed':a.seed,'epoch':a.epoch,'lr':a.lr,'lrmin':a.lrmin,'device':str(device)}
    model=model_factory().to(device); opt=torch.optim.AdamW(model.parameters(),lr=a.lr,weight_decay=0.1)
    generator=torch.Generator().manual_seed(a.seed)
    def loader(offsets,shuffle):
        return DataLoader(Indexed(a.src,offsets),batch_size=a.batch,shuffle=shuffle,collate_fn=collate,num_workers=0,generator=generator if shuffle else torch.Generator().manual_seed(a.seed))
    training=loader(tr,True); verification=loader(tr,False); validation=loader(va,False)
    print(f'MiniMind {VERSION} | device={device} | FP32 | vocab={ChessTokenizer().vocab_size} | params={sum(p.numel() for p in model.parameters()):,}')
    best=math.inf; best_epoch=0; start=1
    if source:
        ck=torch.load(source,map_location='cpu',weights_only=True)
        model.load_state_dict(ck.get('model_state_dict',ck),strict=True)
        print(f'INITIAL | weights={source}',flush=True)
        if a.resume:
            if ck.get('run_config')!=config: p.error('Resume requires identical dataset, split, device and training schedule; use --weights for a new cycle')
            ep=ck['epoch']
            if not 1<=ep<=a.epoch: p.error('Invalid checkpoint epoch')
            if any(f.name.startswith('epoch_') and f.suffix=='.pt' and f.stem[6:].isdigit() and int(f.stem[6:])>ep for f in existing): p.error('Resume from latest checkpoint only')
            opt.load_state_dict(ck['optimizer_state_dict']); generator.set_state(ck['loader_rng']); restore_rng(ck['rng'],device)
            best=ck['best_loss']; best_epoch=ck['best_epoch']; best_state=ck['best_state']; start=ep+1
            save(best_state,out/'best.pt')
            print(f'RESUME epoch={ep} | BEST={best_epoch} loss={best:.6f}',flush=True)
        del ck
    if not a.resume:
        v=phase(model,verification,device,0,a.epoch,'VERIF'); w=phase(model,validation,device,0,a.epoch,'VALID')
        best=w; best_state=snapshot(model)
        # Archive old runs on continuation. Never destroy source weights implicitly.
        if existing:
            if a.clean:
                for f in existing: f.unlink()
            else:
                archive=out/'history'/str(time.time_ns()); archive.mkdir(parents=True)
                for f in existing: f.rename(archive/f.name)
                print(f'Previous checkpoints preserved in {archive}',flush=True)
        save(best_state,out/'best.pt')
        print(f'BASE | VERIF={v:.6f} VALID={w:.6f} | BEST epoch=000',flush=True)
    for ep in range(start,a.epoch+1):
        lr=a.lrmin+(a.lr-a.lrmin)*0.5*(1+math.cos(math.pi*(ep-1)/max(1,a.epoch-1)))
        for group in opt.param_groups: group['lr']=lr
        t=phase(model,training,device,ep,a.epoch,'TRAIN',opt); v=phase(model,verification,device,ep,a.epoch,'VERIF'); w=phase(model,validation,device,ep,a.epoch,'VALID')
        if w<best: best=w; best_epoch=ep; best_state=snapshot(model)
        ck={'epoch':ep,'model_state_dict':model.state_dict(),'optimizer_state_dict':opt.state_dict(),'loss':w,'train_loss':t,'verif_loss':v,'lr':lr,'version':VERSION,'vocab_size':ChessTokenizer().vocab_size,'seed':a.seed,'run_config':config,'loader_rng':generator.get_state(),'rng':rng_state(device),'best_loss':best,'best_epoch':best_epoch,'best_state':best_state}
        save(ck,out/f'epoch_{ep:04d}.pt'); save(best_state,out/'best.pt')
        print(f'EPOCH {ep:03d} | lr={lr:.8g} | TRAIN={t:.6f} VERIF={v:.6f} VALID={w:.6f} | BEST epoch={best_epoch:03d} loss={best:.6f}')
if __name__=='__main__': main()
