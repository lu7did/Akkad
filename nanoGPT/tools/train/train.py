"""Kraken v0.1.37: compatible epoch checkpoints, transactional recovery and extensions."""
from kraken_common import *
from kraken_extension import resolve_extensions, extension_for_epoch, scheduled_lr
import contextlib, importlib.util, io, numpy as np, torch, signal
from backend import EXPECTED_CONFIG, UPSTREAM, WEIGHTS_SHA, META_SHA, MODEL_BLOB, REVISION, device_for, sync

BLOCK=128
RECOVERY_VERSION=1
CHECKPOINT_SECONDS=900
PHASES={'train':0,'verify':1,'validate':2}


def load_model(path,device):
    bar=Progress('Load '+path.name,1,'checkpoint')
    ck=torch.load(path,map_location='cpu',weights_only=True)
    if ck['model_args']!=EXPECTED_CONFIG: raise ValueError('Incompatible original architecture')
    spec=importlib.util.spec_from_file_location('kraken_upstream_model',UPSTREAM/'model.py'); mod=importlib.util.module_from_spec(spec); sys.modules[spec.name]=mod; spec.loader.exec_module(mod)
    with contextlib.redirect_stdout(io.StringIO()): model=mod.GPT(mod.GPTConfig(**ck['model_args']))
    state={k.removeprefix('_orig_mod.'):v for k,v in ck['model'].items()}
    if len(state)!=len(ck['model']): raise ValueError('Duplicate model keys')
    model.load_state_dict(state,strict=True)
    if sum(p.numel() for p in model.parameters())!=25269760: raise ValueError('Unexpected parameter count')
    model=model.to(device); bar.done(); return model,ck

class TokenBlocks:
    """Non-overlapping targets across the whole stream, every target exactly once per pass."""
    def __init__(self,path,tokens):
        if tokens<2 or Path(path).stat().st_size!=2*tokens: raise ValueError('Invalid token stream length')
        self.data=np.memmap(path,mode='r',dtype='<u2'); self.n=tokens-1; self.blocks=(self.n+BLOCK-1)//BLOCK
    def batch(self,ids,device):
        positions=np.asarray(ids,dtype=np.int64)[:,None]*BLOCK+np.arange(BLOCK,dtype=np.int64)[None,:]
        good=positions<self.n; positions=np.minimum(positions,self.n-1)
        x=np.asarray(self.data[positions],dtype=np.int64); y=np.asarray(self.data[positions+1],dtype=np.int64); y[~good]=-1
        return torch.from_numpy(x).to(device),torch.from_numpy(y).to(device),int(good.sum())
    def token_count(self,ids):
        return sum(min(BLOCK,self.n-int(i)*BLOCK) for i in ids)


def autocast(device,dtype):
    return torch.autocast(device_type=device,dtype=torch.bfloat16) if dtype=='bf16' else contextlib.nullcontext()


def evaluation_event(label,i,x,y,n,dtype,value,retry=None,error=None):
    # Tokens are retained verbatim for reproducible diagnosis; JSON has no NaN literals.
    event=dict(time=time.strftime('%Y-%m-%dT%H:%M:%S%z'),label=label,
               block_start=i,block_end=i+x.shape[0],token_offset=i*BLOCK,
               target_tokens=n,device=str(x.device),dtype=dtype,loss=str(value),
               fp32_loss=None if retry is None else str(retry),error=error,
               x=x.detach().cpu().tolist(),y=y.detach().cpu().tolist())
    with (DATA/'kraken_numeric_errors.jsonl').open('a',encoding='utf-8') as f:
        f.write(json.dumps(event,allow_nan=False)+'\n'); f.flush(); os.fsync(f.fileno())
    print(f'\n[NUMERIC] {label} blocks={i}:{i+x.shape[0]} offset={i*BLOCK} dtype={dtype} loss={value} fp32={retry} error={error}',flush=True)


def evaluate(model,ds,batch,device,dtype,label):
    model.eval(); bar=Progress(label,ds.n,'target tokens'); loss_sum=0.; done=0
    with torch.inference_mode():
        for i in range(0,ds.blocks,batch):
            x,y,n=ds.batch(range(i,min(i+batch,ds.blocks)),device)
            with autocast(device,dtype): _,loss=model(x,targets=y)
            value=float(loss.detach().item())
            if not math.isfinite(value):
                if dtype!='bf16':
                    evaluation_event(label,i,x,y,n,dtype,value)
                    raise RuntimeError(label+f': nonfinite FP32 loss at block {i}; recovery checkpoint preserved')
                # Keep the original incident even if the retry raises or the process dies.
                evaluation_event(label,i,x,y,n,dtype,value)
                try:
                    with torch.autocast(device_type=device,enabled=False): _,loss=model(x,targets=y)
                    retry=float(loss.detach().item())
                except Exception as exc:
                    evaluation_event(label,i,x,y,n,dtype,value,error=repr(exc))
                    raise
                evaluation_event(label,i,x,y,n,dtype,value,retry=retry)
                if not math.isfinite(retry):
                    raise RuntimeError(label+f': nonfinite loss in BF16 and FP32 at block {i}; recovery checkpoint preserved')
                value=retry  # Count this batch once, with its actual FP32 loss.
            loss_sum+=value*n; done+=n; bar.update(done,f'loss={loss_sum/done:.6f}')
    return loss_sum/done


def train_epoch(model,ds,opt,a,device,epoch,resume=None,checkpoint=None,interval=CHECKPOINT_SECONDS,extension=None):
    model.train(); rng=np.random.default_rng(a.seed+epoch); order=rng.permutation(ds.blocks); stride=a.batch*a.grad_accum; steps=(ds.blocks+stride-1)//stride; target=extension['target_epoch'] if extension else a.epochs
    bar=Progress(f'Epoch {epoch:02d}/{target:02d} train',ds.n,'target tokens')
    total=0.; done=0; first_step=0; lr=None
    if resume is not None:
        first_step=resume['next_step']; done=resume['done']; total=resume['loss_sum']; lr=resume['lr']
        # A permutation visits each full block once, with at most one short block.
        short=ds.n%BLOCK
        count=min(first_step*stride,ds.blocks)
        expected=count*BLOCK
        if short and np.any(order[:count]==ds.blocks-1): expected-=BLOCK-short
        if not 0<first_step<steps or done!=expected or not math.isfinite(total) or not math.isfinite(lr):
            raise RuntimeError('Invalid recovery cursor; no training started')
        print(f'\n[RESUME] epoch={epoch} optimizer_step={first_step}/{steps} tokens={done}/{ds.n}',flush=True)
        bar.update(done,f'loss={total/done:.6f} lr={lr:.3e}')
    last_save=time.monotonic(); interrupted=False
    def stop_at_boundary(signum,frame):
        nonlocal interrupted
        interrupted=True
    # Ctrl+C is deferred until the complete optimizer update; partial accumulation is never persisted.
    old_handler=signal.signal(signal.SIGINT,stop_at_boundary)
    try:
        for j in range(first_step,steps):
            i=j*stride; ids=order[i:i+stride]; group_tokens=ds.token_count(ids); opt.zero_grad(set_to_none=True)
            lr=scheduled_lr(epoch,j,steps,a.epochs,a.lr,a.min_lr,extension)
            for g in opt.param_groups: g['lr']=lr
            for k in range(0,len(ids),a.batch):
                x,y,n=ds.batch(ids[k:k+a.batch],device)
                with autocast(device,a.dtype): _,loss=model(x,targets=y)
                value=float(loss.detach().item())
                if not math.isfinite(value): raise RuntimeError(f'Nonfinite train loss epoch={epoch} step={j} microbatch={k}')
                (loss*(n/group_tokens)).backward(); done+=n; total+=value*n
                if done<ds.n: bar.update(done,f'loss={total/done:.6f} lr={lr:.3e}')
            norm=torch.nn.utils.clip_grad_norm_(model.parameters(),a.clip,foreach=False)
            if not bool(torch.isfinite(norm).item()): raise RuntimeError(f'Nonfinite gradients epoch={epoch} step={j}')
            opt.step()
            final=j+1==steps
            if checkpoint is not None and (final or interrupted or time.monotonic()-last_save>=interval):
                cursor=dict(phase='verify' if final else 'train',next_step=j+1,done=done,loss_sum=total,lr=lr)
                checkpoint(cursor)
                last_save=time.monotonic()
            if interrupted: raise KeyboardInterrupt('Kraken interrupted at a complete optimizer step')
    finally:
        signal.signal(signal.SIGINT,old_handler)
    bar.done(f'loss={total/done:.6f} lr={lr:.3e}'); return total/done,lr


def save_pt(path,obj):
    tmp=path.with_suffix('.pt.part'); bar=Progress('Save '+path.name,1,'checkpoint')
    with tmp.open('wb') as f:
        torch.save(obj,f); f.flush(); os.fsync(f.fileno())
    os.replace(tmp,path); bar.done(); return metadata(path)


def atomic_copy(src,dest):
    tmp=dest.with_suffix(dest.suffix+'.part'); bar=Progress('Copy '+dest.name,src.stat().st_size,'bytes'); n=0
    with src.open('rb') as f,tmp.open('wb') as out:
        for chunk in iter(lambda:f.read(4*1024*1024),b''): out.write(chunk); n+=len(chunk); bar.update(n)
        out.flush(); os.fsync(out.fileno())
    os.replace(tmp,dest)


def rng_state(device):
    return {'cpu':torch.get_rng_state(),'accelerator':getattr(torch,device).get_rng_state_all() if device!='cpu' else []}


def restore_rng(state,device):
    torch.set_rng_state(state['cpu']);
    if device!='cpu': getattr(torch,device).set_rng_state_all(state['accelerator'])


def assert_finite(obj,label):
    if isinstance(obj,torch.Tensor):
        if (obj.is_floating_point() or obj.is_complex()) and not bool(torch.isfinite(obj).all().item()):
            raise RuntimeError(f'Nonfinite checkpoint tensor: {label}; previous recovery preserved')
    elif isinstance(obj,dict):
        for k,v in obj.items(): assert_finite(v,f'{label}.{k}')
    elif isinstance(obj,(list,tuple)):
        for k,v in enumerate(obj): assert_finite(v,f'{label}.{k}')


class Recovery:
    """Two independent slots. Never replace the latest valid slot until the other commits."""
    def __init__(self,cfg,epoch,parent,ds,a):
        self.cfg=cfg; self.epoch=epoch; self.parent=parent; self.ds=ds; self.a=a; self.slot=None; self.generation=0

    def path(self,slot): return CK/f'recovery-{slot}.pt'
    def manifest(self,slot): return CK/f'recovery-{slot}.json'

    def validate_cursor(self,c):
        steps=(self.ds.blocks+self.a.batch*self.a.grad_accum-1)//(self.a.batch*self.a.grad_accum)
        if c['phase'] not in PHASES or not isinstance(c['next_step'],int) or not 0<c['next_step']<=steps:
            raise ValueError('Invalid recovery step')
        if not isinstance(c['done'],int) or not 0<c['done']<=self.ds.n or not all(math.isfinite(c[k]) for k in ('loss_sum','lr')):
            raise ValueError('Invalid recovery metrics')
        if c['phase']=='train' and (c['next_step']==steps or c['done']==self.ds.n): raise ValueError('Invalid training cursor')
        if c['phase']!='train' and (c['next_step']!=steps or c['done']!=self.ds.n): raise ValueError('Incomplete training cursor')
        if c['phase']=='validate' and not math.isfinite(c['verify_loss']): raise ValueError('Invalid verify loss')

    def candidates(self):
        candidates=[]; matching=False; unknown=False
        for slot in ('a','b'):
            p=self.manifest(slot)
            if not p.exists():
                if self.path(slot).exists():
                    unknown=True
                    print(f'[RECOVERY] checkpoint without manifest: {self.path(slot).name}',flush=True)
                continue
            try:
                m=read_json(p)
                if m['epoch']<self.epoch: continue  # Already committed, not a resume source.
                if m['config']!=self.cfg or m['epoch']!=self.epoch or m['parent_sha']!=self.parent:
                    raise RuntimeError(f'Incompatible recovery metadata {p}; archive explicitly, nothing overwritten')
                matching=True
                if m['version']!=RECOVERY_VERSION or m['slot']!=slot or not isinstance(m['generation'],int) or m['generation']<1:
                    raise ValueError('Invalid recovery manifest')
                self.validate_cursor(m['cursor'])
                if Path(m['file']['path']).resolve()!=self.path(slot).resolve(): raise ValueError('Invalid recovery path')
                path=check_meta(m['file'])
                candidates.append((m['generation'],slot,path,m))
            except RuntimeError as exc:
                if str(exc).startswith('Incompatible recovery metadata'): raise
                print(f'[RECOVERY] ignored {p.name}: {exc}',flush=True)
            except (OSError,ValueError,KeyError,TypeError) as exc:
                unknown=True
                print(f'[RECOVERY] ignored {p.name}: {exc}',flush=True)
        if (matching or unknown) and not candidates:
            raise RuntimeError('No intact matching recovery slot; preserve files and inspect before restarting')
        return sorted(candidates,key=lambda item:item[0],reverse=True)

    def load(self,device):
        candidates=self.candidates()
        for generation,slot,path,m in candidates:
            try:
                model,ck=load_model(path,device)
                expected=dict(version=RECOVERY_VERSION,slot=slot,generation=generation,parent_sha=self.parent,cursor=m['cursor'])
                if ck.get('recovery')!=expected or ck.get('kraken_config')!=self.cfg or ck.get('epoch')!=self.epoch:
                    raise ValueError('Recovery checkpoint metadata mismatch')
                if 'optimizer' not in ck or 'rng' not in ck: raise ValueError('Incomplete recovery checkpoint')
                assert_finite(ck['model'],'model'); assert_finite(ck['optimizer'],'optimizer')
                self.slot=slot; self.generation=generation
                print(f'[RECOVERY] loaded {path.name} epoch={self.epoch} phase={m["cursor"]["phase"]} step={m["cursor"]["next_step"]}',flush=True)
                return model,ck,m['cursor']
            except (OSError,RuntimeError,ValueError,KeyError,TypeError) as exc:
                print(f'[RECOVERY] cannot load {path.name}: {exc}',flush=True)
                # Do not retain failed model tensors while trying the other slot.
                model=None; ck=None
        if candidates: raise RuntimeError('No usable recovery checkpoint; originals preserved')
        return None

    def save(self,model,opt,device,cursor):
        self.validate_cursor(cursor)
        assert_finite(model.state_dict(),'model'); assert_finite(opt.state_dict(),'optimizer')
        slot='b' if self.slot=='a' else 'a'; generation=self.generation+1
        extra=dict(version=RECOVERY_VERSION,slot=slot,generation=generation,parent_sha=self.parent,cursor=cursor)
        info=save_pt(self.path(slot),dict(model=model.state_dict(),model_args=EXPECTED_CONFIG,
                     optimizer=opt.state_dict(),epoch=self.epoch,kraken_config=self.cfg,rng=rng_state(device),recovery=extra))
        atomic_json(self.manifest(slot),dict(**extra,epoch=self.epoch,config=self.cfg,file=info))
        self.slot=slot; self.generation=generation
        print(f'\n[RECOVERY] saved {self.path(slot).name} epoch={self.epoch} phase={cursor["phase"]} step={cursor["next_step"]} tokens={cursor["done"]}',flush=True)


def add_train_args(p):
    p.add_argument('--device',default='xpu'); p.add_argument('--epochs',type=int,default=10); p.add_argument('--patience',type=int,default=2); p.add_argument('--lr',type=float,default=3e-4); p.add_argument('--min-lr',type=float,default=3e-5); p.add_argument('--batch',type=int,default=16); p.add_argument('--grad-accum',type=int,default=4); p.add_argument('--dtype',choices=['fp32','bf16'],default='bf16'); p.add_argument('--weight-decay',type=float,default=.1); p.add_argument('--clip',type=float,default=1.0); p.add_argument('--extend',type=int,default=None,help='Extend a completed plan to this absolute epoch'); p.add_argument('--extend-min-lr',type=float,default=None,help='Final LR of a new extension (default: last LR / 3)'); return p


def config(a,prepared):
    return dict(plan=plan(a),train_sha=prepared['inputs']['train']['sha256'],val_sha=prepared['inputs']['val']['sha256'],tokens=prepared['tokens'],parent=WEIGHTS_SHA,model_blob=MODEL_BLOB,device=a.device,dtype=a.dtype,epochs=a.epochs,patience=a.patience,lr=a.lr,min_lr=a.min_lr,batch=a.batch,grad_accum=a.grad_accum,weight_decay=a.weight_decay,clip=a.clip,objective='full-character-causal-LM-v1')


def ensure_args(a):
    if min(a.epochs,a.patience,a.batch,a.grad_accum)<1 or not all(math.isfinite(x) for x in (a.lr,a.min_lr,a.weight_decay,a.clip)) or not 0<a.min_lr<=a.lr or a.weight_decay<0 or a.clip<=0: raise ValueError('Invalid training hyperparameters')


def main():
    a=add_train_args(parser('Fine-tune Kraken; resume matching epoch or recovery checkpoint')).parse_args(); ensure_args(a); ensure_dirs(); p=plan(a); original,meta,_=original_assets(); device=device_for(a.device); a.device=device
    print('Kraken trainer v0.1.37: periodic recovery every 15 minutes; checkpoint before verify; persistent extensions',flush=True)
    prep=require_stage('kraken_prepare',p); paths={s:check_meta(prep['inputs'][s]) for s in ('train','val')}; datasets={s:TokenBlocks(paths[s],prep['tokens'][s]) for s in paths}; cfg=config(a,prep)
    statepath=DATA/'kraken_training.json'; previous=None
    if statepath.exists():
        previous=read_json(statepath)
        if previous['config']!=cfg: raise RuntimeError('Kraken run configuration differs. Archive data/kraken_training.json and assets/kraken/checkpoints before intentionally starting a different run; nothing was overwritten.')
        start=check_meta(previous['latest']); history=previous['history']; best_epoch=previous['best_epoch']; best_loss=previous['best_loss']; stale=previous['stale_epochs']; first=history[-1]['epoch']+1; parent=previous['latest']['sha256']
    else:
        start=original; history=[]; best_epoch=0; best_loss=float('inf'); stale=0; first=1; parent=WEIGHTS_SHA
    extensions,target,new_extension=resolve_extensions(previous,a.epochs,a.extend,a.extend_min_lr)
    active=extension_for_epoch(extensions,first)
    # Keep legacy config unchanged for complete checkpoints and MON 10.
    # Bind recovery slots to the exact extension schedule as well as the original config.
    def recovery_config(epoch):
        segment=extension_for_epoch(extensions,epoch)
        return dict(cfg,extension=segment) if segment else cfg
    if new_extension:
        previous=dict(previous,extensions=extensions,complete=False,stop_reason=None)
    if active:
        print(f'[EXTEND] epoch={first} target={target} start_lr={active["start_lr"]:.9g} min_lr={active["min_lr"]:.9g}',flush=True)
    recovery=Recovery(recovery_config(first),first,parent,datasets['train'],a)
    restored=None if previous and previous['complete'] else recovery.load(device)
    if previous is None:
        existing=list(CK.glob('epoch-*.pt'))
        # The only allowable orphan is a first epoch saved before its manifest, with a valid recovery.
        if (CK/'best.pt').exists() or (existing and (restored is None or any(x.name!='epoch-001.pt' for x in existing))):
            raise RuntimeError('Existing Kraken checkpoints without a training state; archive or restore state explicitly')
        if restored is None and any(CK.glob('recovery-*.pt')):
            raise RuntimeError('Recovery files without a usable manifest; preserve and inspect before restarting')
    if restored is not None:
        model,loaded,cursor=restored; restored=None
    else:
        if not previous:
            torch.manual_seed(a.seed)
            if device!='cpu': getattr(torch,device).manual_seed_all(a.seed)
        model,loaded=load_model(start,device); cursor=None
        if previous and (loaded.get('kraken_config')!=cfg or loaded.get('epoch')!=first-1 or loaded.get('kraken_extension')!=extension_for_epoch(extensions,first-1)): raise RuntimeError('Checkpoint metadata mismatch')
        if previous:
            assert_finite(loaded['model'],'model'); assert_finite(loaded['optimizer'],'optimizer')
            print(f'[RESUME] {start.name} validated_epoch={first-1}; next_epoch={first}',flush=True)
    params=[x for x in model.parameters() if x.requires_grad]; groups=[{'params':[x for x in params if x.dim()>=2],'weight_decay':a.weight_decay},{'params':[x for x in params if x.dim()<2],'weight_decay':0.0}]
    opt=torch.optim.AdamW(groups,lr=a.lr,betas=(.9,.95),fused=False,foreach=False)
    if previous or cursor is not None: opt.load_state_dict(loaded['optimizer']); restore_rng(loaded['rng'],device)
    del loaded
    # Restore the old best if the last run stopped after publishing its manifest but before best copy.
    if previous:
        best=CK/f'epoch-{best_epoch:03d}.pt'
        if not (CK/'best.pt').exists() or digest(CK/'best.pt')!=digest(best): atomic_copy(best,CK/'best.pt')
    # Publish a new plan only after its parent, model, optimizer and RNG are restored.
    # A subsequent MON 9 without --extend resumes this plan automatically.
    if new_extension:
        backup=DATA/f'kraken_training.pre-extension-{first-1:03d}.json'
        if not backup.exists(): atomic_copy(statepath,backup)
        atomic_json(statepath,previous)
    # Completed plans (including early stops) must never start another epoch implicitly.
    for epoch in range(first,target+1) if not (previous and previous['complete']) else ():
        if stale>=a.patience: break
        begin=time.monotonic()
        if epoch!=first: recovery=Recovery(recovery_config(epoch),epoch,parent,datasets['train'],a)
        segment=extension_for_epoch(extensions,epoch)
        def persist(c): recovery.save(model,opt,device,c)
        if cursor is None or cursor['phase']=='train':
            tl,lr=train_epoch(model,datasets['train'],opt,a,device,epoch,resume=cursor,checkpoint=persist,extension=segment)
            # The final optimizer step has already committed a recovery checkpoint.
            # Use its exact accumulated loss (not rounded telemetry) for the next phase.
            cursor=read_json(recovery.manifest(recovery.slot))['cursor']
        else:
            tl=cursor['loss_sum']/cursor['done']; lr=cursor['lr']
        if cursor['phase']=='verify':
            vl=evaluate(model,datasets['train'],a.batch,device,a.dtype,f'Epoch {epoch:02d}/{target:02d} verify')
            cursor=dict(cursor,phase='validate',verify_loss=vl)
            persist(cursor)
        else: vl=cursor['verify_loss']
        al=evaluate(model,datasets['val'],a.batch,device,a.dtype,f'Epoch {epoch:02d}/{target:02d} validate')
        improved=al<best_loss
        if improved: best_loss=al; best_epoch=epoch; stale=0
        else: stale+=1
        row=dict(epoch=epoch,train_loss=tl,verify_loss=vl,validate_loss=al,lr=lr,improved=improved,stale_epochs=stale,seconds=time.monotonic()-begin); history.append(row)
        checkpoint=CK/f'epoch-{epoch:03d}.pt'; info=save_pt(checkpoint,dict(model=model.state_dict(),model_args=EXPECTED_CONFIG,optimizer=opt.state_dict(),epoch=epoch,kraken_config=cfg,kraken_extension=segment,rng=rng_state(device),history=history,best_epoch=best_epoch,best_loss=best_loss,stale_epochs=stale))
        previous=dict(config=cfg,history=history,best_epoch=best_epoch,best_loss=best_loss,stale_epochs=stale,latest=info,extensions=extensions,complete=(epoch==target or stale>=a.patience),stop_reason='patience' if stale>=a.patience else 'max_epochs' if epoch==target else None)
        atomic_json(statepath,previous)
        if improved: atomic_copy(checkpoint,CK/'best.pt')
        print(f'Epoch {epoch}: train={tl:.6f} verify={vl:.6f} validate={al:.6f} best={best_loss:.6f} (epoch {best_epoch}) patience={stale}/{a.patience}',flush=True)
        parent=info['sha256']; cursor=None
    if previous is None: raise RuntimeError('No epoch completed')
    best=CK/f'epoch-{previous["best_epoch"]:03d}.pt'
    if not (CK/'best.pt').exists() or digest(CK/'best.pt')!=digest(best): atomic_copy(best,CK/'best.pt')
    if not previous['complete']: raise RuntimeError('Training not completed; resume MON 9')
    if previous['stop_reason']=='patience': print(f'\nEarly stop: {len(history)}/{target} epochs, best epoch {best_epoch}; ETA=00:00:00 (stopped)',flush=True)
    original_assets(); stage_manifest('kraken_train',p,{'best':metadata(CK/'best.pt'),'state':metadata(statepath)},{'config':cfg,'best_epoch':best_epoch,'best_loss':best_loss,'epochs_completed':len(history),'extensions':extensions,'target_epochs':target,'stop_reason':previous['stop_reason']})

if __name__=='__main__': main()
