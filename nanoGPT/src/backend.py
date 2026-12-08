"""Frozen upstream nanoGPT inference; original Chimera or explicitly exported Kraken."""
import contextlib, hashlib, importlib.util, io, json, math, pickle, re, sys
from pathlib import Path
from collections import defaultdict

VERSION='0.1.36'
ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/'assets'/'chimera'
UPSTREAM=ROOT/'tools'/'train'/'upstream'
REVISION='3adf61e154c3fe3fca428ad6bc3818b27a3b8291'
WEIGHTS_SHA='156cfbe75523adc21eae0e763866115db21e96228362fd47345ba5de6f9dc25c'
WEIGHTS_SIZE=303296172
META_SHA='2e463955911e0fe6bf254b02a9f6fafdf53e4bae3dd191d0dc5df1fd76088f8b'
EXPECTED_CONFIG=dict(block_size=128,vocab_size=58,n_layer=8,n_head=8,n_embd=512,dropout=0.05,bias=False)
WEIGHTS='kingpt_chimera_1m-iters.pt'
MODEL_BLOB='c698f8b60129d793494de058b0dd4e318c0dcb5e'
META_BLOB='517c66fe73fc1bcb893b5e09720ee72ee32e652a'

def sha256(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()

def git_blob(raw): return hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()

class PlainPickle(pickle.Unpickler):
    def find_class(self,module,name): raise pickle.UnpicklingError('globals forbidden in vocabulary')
    def persistent_load(self,pid): raise pickle.UnpicklingError('persistent IDs forbidden')

def vocab(path):
    raw=Path(path).read_bytes()
    if len(raw)>100000: raise ValueError('oversized vocabulary')
    meta=PlainPickle(io.BytesIO(raw)).load(); stoi=meta['stoi']; itos=meta['itos']
    if not isinstance(stoi,dict) or not isinstance(itos,dict) or len(stoi)!=58 or set(stoi.values())!=set(range(58)) or any(not isinstance(c,str) or len(c)!=1 or itos.get(i)!=c for c,i in stoi.items()): raise ValueError('unexpected original 58-character vocabulary')
    return stoi,itos

def prompt(fen):
    if len(fen.split())!=6: raise ValueError('NanoGPT requires six-field FEN')
    return '<|position-start|>\nFEN: '+fen+'\nBest move (UCI): '

def device_for(name):
    import torch
    if name=='auto': name='xpu' if hasattr(torch,'xpu') and torch.xpu.is_available() else 'cuda' if torch.cuda.is_available() else 'cpu'
    if name=='xpu' and not (hasattr(torch,'xpu') and torch.xpu.is_available()): raise RuntimeError('XPU unavailable; no silent CPU fallback')
    if name=='cuda' and not torch.cuda.is_available(): raise RuntimeError('CUDA unavailable')
    if name not in ('cpu','xpu','cuda'): raise ValueError('device must be auto/cpu/xpu/cuda')
    return name

def sync(device):
    import torch
    if device in ('xpu','cuda'): getattr(torch,device).synchronize()

class NanoGPT:
    def __init__(self,assets=ASSETS,device='auto',batch=8,weights=None):
        import torch
        self.assets=Path(assets); self.device=device_for(device); self.batch=int(batch)
        if self.batch<1: raise ValueError('batch must be positive')
        source=UPSTREAM/'model.py'
        asset_dir=self.assets.resolve()
        kraken_dir=(ROOT/'assets'/'kraken').resolve()
        preview_match=re.fullmatch(r'epoch-([0-9]{3,})-([0-9a-f]{12})',asset_dir.name) if asset_dir.parent==kraken_dir/'preview' else None
        is_kraken=asset_dir==kraken_dir or preview_match is not None
        weights=Path(weights) if weights else self.assets/('kraken.pt' if is_kraken else WEIGHTS)
        if git_blob(source.read_bytes())!=MODEL_BLOB: raise ValueError('upstream model.py blob mismatch')
        manifest=json.loads((self.assets/'manifest.json').read_text(encoding='utf-8'))
        if manifest.get('revision')!=REVISION or manifest.get('model_blob')!=MODEL_BLOB: raise ValueError('setup manifest revision mismatch; run run_setup.ps1')
        if is_kraken:
            if weights.resolve()!=(self.assets/'kraken.pt').resolve() or manifest.get('kind')!='kraken-finetune' or manifest.get('parent_weights')!=WEIGHTS_SHA:
                raise ValueError('Kraken requires explicitly exported kraken.pt and provenance manifest')
            if preview_match and (manifest.get('preview') is not True or manifest.get('best_epoch')!=int(preview_match[1]) or not re.fullmatch(r'[0-9a-f]{64}',str(manifest.get('source_checkpoint_sha256',''))) or manifest['source_checkpoint_sha256'][:12]!=preview_match[2]):
                raise ValueError('Kraken preview provenance mismatch')
            if manifest['files'].get('kraken.pt',{}).get('size',manifest['files'].get('kraken.pt',{}).get('bytes'))!=weights.stat().st_size:
                raise ValueError('Kraken weights size mismatch')
        elif sha256(weights)!=WEIGHTS_SHA or weights.stat().st_size!=WEIGHTS_SIZE: raise ValueError('not the validated Chimera checkpoint')
        if sha256(self.assets/'meta.pkl')!=META_SHA: raise ValueError('not the validated Chimera vocabulary')
        for p in (self.assets/'meta.pkl',weights):
            if manifest['files'].get(p.name,{}).get('sha256')!=sha256(p): raise ValueError('asset integrity mismatch: '+str(p))
        if git_blob((self.assets/'meta.pkl').read_bytes())!=META_BLOB: raise ValueError('vocabulary differs from upstream evaluation vocabulary')
        self.stoi,self.itos=vocab(self.assets/'meta.pkl')
        # Import the pinned upstream file, never a similarly named local model.py.
        spec=importlib.util.spec_from_file_location('akkad_nanogpt_upstream',source)
        mod=importlib.util.module_from_spec(spec); sys.modules[spec.name]=mod; spec.loader.exec_module(mod)
        ck=torch.load(weights,map_location='cpu',weights_only=True)
        if is_kraken and (ck.get('kind')!='kraken-finetune' or ck.get('parent_weights')!=WEIGHTS_SHA or ck.get('epoch')!=manifest.get('best_epoch')): raise ValueError('Kraken checkpoint provenance mismatch')
        if ck['model_args']!=EXPECTED_CONFIG: raise ValueError('unexpected Chimera model_args: '+str(ck['model_args']))
        cfg=mod.GPTConfig(**ck['model_args']); state={k.removeprefix('_orig_mod.'):v for k,v in ck['model'].items()}
        if len(state)!=len(ck['model']): raise ValueError('duplicate normalized tensor keys')
        if cfg.vocab_size != len(self.stoi): raise ValueError('checkpoint vocabulary mismatch')
        with contextlib.redirect_stdout(sys.stderr): self.model=mod.GPT(cfg)
        self.model.load_state_dict(state,strict=True); del state,ck
        self.model.eval().requires_grad_(False).to(self.device)
        self.config=vars(cfg).copy(); self.params=sum(p.numel() for p in self.model.parameters())
        if self.params!=25269760: raise ValueError('unexpected parameter count')
        self.signature={'revision':REVISION,'weights':manifest['files'][weights.name]['sha256'],'meta':manifest['files']['meta.pkl']['sha256'],'model_blob':MODEL_BLOB,'device':self.device,'torch':torch.__version__,'batch':self.batch,'scoring':'uci-newline-v1'}
    def encode(self,text): return [self.stoi[c] for c in text]
    def ids(self,fen,move):
        prefix=self.encode(prompt(fen)); suffix=self.encode(move+'\n')
        if len(prefix)+len(suffix)-1>self.model.config.block_size: raise ValueError('prompt exceeds checkpoint context; no truncation')
        return prefix,suffix
    def scores(self,fen,moves):
        """Joint probability of exact UCI followed by newline, unmasked vocabulary.
        Full upstream forward with targets returns all logits. Group by length; no padding.
        """
        import torch
        if not moves or len(set(moves))!=len(moves): raise ValueError('empty/duplicate move list')
        groups=defaultdict(list); result={}
        for m in moves:
            p,s=self.ids(fen,m); groups[len(s)].append((m,p,s))
        with torch.inference_mode():
            for group in groups.values():
                for i in range(0,len(group),self.batch):
                    part=group[i:i+self.batch]; x=torch.tensor([p+s[:-1] for _,p,s in part],dtype=torch.long,device=self.device)
                    # Upstream returns full time axis only when targets is supplied. The dummy loss is discarded.
                    logits,_=self.model(x,targets=x)
                    start=len(part[0][1])-1; targets=torch.tensor([s for _,_,s in part],dtype=torch.long,device=self.device)
                    lp=logits[:,start:,:].float().log_softmax(-1).gather(-1,targets.unsqueeze(-1)).squeeze(-1).sum(-1).cpu().tolist()
                    if not all(math.isfinite(v) for v in lp): raise ValueError('nonfinite sequence score')
                    result.update((row[0],v) for row,v in zip(part,lp))
        return result
