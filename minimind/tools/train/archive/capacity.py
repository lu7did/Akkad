#!/usr/bin/env python3
"""MiniMind capacity diagnostics v0.1.11. No optimizer, no weight updates."""
import argparse, collections, hashlib, json, math, random, time, sys
from pathlib import Path
from chess_sft import CONFIG, DEFAULT_TOKENIZER, ROOT, fields, board_from_expanded, prefix_ids, encode_example, load_tokenizer
VERSION='0.1.11'

def entropy(counts):
    n=sum(counts)
    return -sum((c/n)*math.log2(c/n) for c in counts if c) if n else None

def sample_file(path,k,seed):
    rng=random.Random(seed); sample=[]; digest=hashlib.sha256(); n=0
    with open(path,'rb') as f:
        for line in f:
            n+=1; digest.update(line)
            try: row=fields(json.loads(line))
            except (ValueError,TypeError,KeyError,IndexError) as exc: raise ValueError(f'JSONL line {n}: {exc}') from exc
            if n<=k: sample.append(row)
            else:
                j=rng.randrange(n)
                if j<k: sample[j]=row
            if n%1000000==0: print(f'Scan {n:,} | sample={len(sample):,}',file=sys.stderr,flush=True)
    if not n: raise ValueError('empty dataset')
    rng.shuffle(sample)
    return sample,n,digest.hexdigest()

def data_stats(rows):
    import numpy as np
    joint=collections.defaultdict(collections.Counter); moves=collections.Counter(); squares=[collections.Counter() for _ in range(64)]; phase=collections.Counter(); legal_counts=[]; alphabet='.PNBRQKpnbrqk'; onehot=[]
    for fen,move in rows:
        board=board_from_expanded(fen)
        if move not in {m.uci() for m in board.legal_moves}: raise ValueError(f'illegal reference: {fen} {move}')
        joint[fen][move]+=1; moves[move]+=1; legal_counts.append(board.legal_moves.count())
        layout=fen[:64]; onehot.append([alphabet.index(c) for c in layout])
        for c,counts in zip(layout,squares): counts[c]+=1
        # Conventional material-phase proxy, not actual move number.
        m=sum(layout.count(c)*w for c,w in [('n',1),('N',1),('b',1),('B',1),('r',2),('R',2),('q',4),('Q',4)])
        phase['high_material' if m>=18 else 'low_material' if m<=6 else 'intermediate_material']+=1
    n=len(rows); repeated=[c for c in joint.values() if sum(c.values())>1]; nr=sum(sum(c.values()) for c in repeated)
    h=sum(sum(c.values())*entropy(c.values()) for c in joint.values())/n
    # centered one-hot board features only (not intrinsic dimension of policy).
    a=np.eye(13,dtype=np.float32)[np.asarray(onehot)].reshape(n,832); a-=a.mean(0)
    s=np.linalg.svd(a,compute_uv=False); var=s*s; total=float(var.sum()); p=var/total if total else var
    r95=int(np.searchsorted(np.cumsum(p),.95)+1) if total else 0
    return {'sample_records':n,'distinct_fens':len(joint),'duplicate_record_fraction':1-len(joint)/n,'empirical_fen_entropy_bits':entropy([sum(c.values()) for c in joint.values()]),'move_entropy_bits':entropy(moves.values()),'empirical_conditional_move_entropy_bits':h,'repeated_fen_records':nr,'conditional_entropy_repeated_only_bits':sum(sum(c.values())*entropy(c.values()) for c in repeated)/nr if nr else None,'mean_square_entropy_bits':sum(entropy(c.values()) for c in squares)/64,'square_entropies_bits':[entropy(c.values()) for c in squares],'material_phase_counts':dict(phase),'mean_legal_moves':sum(legal_counts)/n,'board_onehot_pca95_dimensions':r95,'board_onehot_features':832,'warning':'Empirical conditional entropy is downward biased for rare FENs; PCA describes board features, not minimal model size.'}

def parameter_count(d,l):
    ff=math.ceil(math.pi*d/64)*64
    return 100*d+l*(3*d*d+3*d*ff+2*d+2*(d//8))+d,ff

def rank_stats(a):
    import numpy as np
    a=np.asarray(a,dtype=np.float64); a-=a.mean(0); s=np.linalg.svd(a,compute_uv=False); t=s.sum()
    p=s[s>0]/t if t else np.array([])
    return {'effective_rank':float(np.exp(-(p*np.log(p)).sum())) if t else 0.,'rank_ceiling':min(a.shape[0]-1,a.shape[1]),'relative_effective_rank':float(np.exp(-(p*np.log(p)).sum())/min(a.shape[0]-1,a.shape[1])) if t and a.shape[0]>1 else 0.}

def device_for(name):
    import torch
    if name=='auto':
        name='cuda' if torch.cuda.is_available() else 'xpu' if hasattr(torch,'xpu') and torch.xpu.is_available() else 'mps' if torch.backends.mps.is_available() else 'cpu'
    if name=='cuda' and not torch.cuda.is_available(): raise ValueError('CUDA unavailable')
    if name=='xpu' and not (hasattr(torch,'xpu') and torch.xpu.is_available()): raise ValueError('XPU unavailable')
    if name=='mps' and not torch.backends.mps.is_available(): raise ValueError('MPS unavailable')
    return torch.device(name)

def probe(rows,tok,d,l,device,batch,grad_batch,seed,repeats):
    import torch, numpy as np
    sys.path.insert(0,str(ROOT/'src'))
    from model_minimind import MiniMindConfig,MiniMindForCausalLM
    torch.manual_seed(seed)
    model=MiniMindForCausalLM(MiniMindConfig(**dict(CONFIG,hidden_size=d,num_hidden_layers=l))).to(device).eval()
    backend=getattr(torch,device.type,None)
    def sync():
        if device.type!='cpu' and hasattr(backend,'synchronize'): backend.synchronize()
    def memory():
        if device.type in ('cuda','xpu') and hasattr(backend,'max_memory_allocated'): return int(backend.max_memory_allocated(device))
        return None
    if device.type in ('cuda','xpu') and hasattr(backend,'reset_peak_memory_stats'): backend.reset_peak_memory_stats(device)
    actual=sum(p.numel() for p in model.parameters()); layers=[model.model.embed_tokens,*model.model.layers,model.model.norm]; reps=[[] for _ in layers]; handles=[]; idx=None
    def hook(i):
        def collect(mod,args,out):
            h=out[0] if isinstance(out,tuple) else out
            reps[i].append(h[torch.arange(h.shape[0],device=h.device),idx].detach().float().cpu().numpy())
        return collect
    def batchify(examples,full=False):
        ids=[]; labels=[]
        for fen,move in examples:
            x,y=encode_example(tok,fen,move) if full else (prefix_ids(tok,fen),None)
            ids.append(x); labels.append(y)
        t=max(map(len,ids)); z=torch.tensor([x+[tok.pad_token_id]*(t-len(x)) for x in ids],device=device)
        ends=torch.tensor([len(x)-1 for x in ids],device=device)
        y=torch.tensor([x+[-100]*(t-len(x)) for x in labels],device=device) if full else None
        return z,ends,y
    x,idx,_=batchify(rows[:batch]);
    with torch.no_grad():
        model(input_ids=x); sync(); start=time.perf_counter()
        for _ in range(repeats): model(input_ids=x)
        sync(); elapsed=(time.perf_counter()-start)/repeats
        for i,layer in enumerate(layers): handles.append(layer.register_forward_hook(hook(i)))
        try:
            for j in range(0,len(rows),batch):
                x,idx,_=batchify(rows[j:j+batch]); model(input_ids=x)
        finally:
            for h in handles: h.remove()
    ranks=[dict(layer='embedding' if i==0 else 'final_norm' if i==len(layers)-1 else f'block_{i}',**rank_stats(np.concatenate(v))) for i,v in enumerate(reps)]
    del reps
    # Exact reverse-mode directional Jacobian probe for a fixed random logit direction.
    x,idx,_=batchify(rows[:grad_batch]); holder=[]
    def capture(mod,args,out): holder.append(out)
    h=model.model.embed_tokens.register_forward_hook(capture)
    try:
        out=model(input_ids=x).logits[torch.arange(len(x),device=device),idx]
        v=torch.randn_like(out); v=v/v.norm().clamp_min(1e-12)
        jtv=torch.autograd.grad((out*v).sum(),holder[0])[0]; jac=float(jtv.norm().item())
    finally: h.remove()
    del out,v,jtv,holder
    x,_,y=batchify(rows[:grad_batch],True); model.zero_grad(set_to_none=True)
    loss=model(input_ids=x,labels=y).loss; loss.backward(); sync()
    grads=[]
    for i,layer in enumerate(model.model.layers):
        ps=list(layer.parameters()); g=sum(float(p.grad.detach().float().square().sum().item()) for p in ps if p.grad is not None); w=sum(float(p.detach().float().square().sum().item()) for p in ps)
        grads.append({'layer':i+1,'gradient_l2':math.sqrt(g),'gradient_to_weight_l2':math.sqrt(g/w) if w else None})
    peak=memory(); model.zero_grad(set_to_none=True)
    t=sum(len(prefix_ids(tok,f)) for f,_ in rows)/len(rows); _,ff=parameter_count(d,l)
    flops=2*l*t*(3*d*d+3*d*ff)+2*l*d*t*t+2*t*d*100
    result={'dim':d,'layers':l,'parameters':actual,'formula_parameters':parameter_count(d,l)[0],'ff_dim':ff,'fp32_weights_bytes':4*actual,'adamw_fp32_structural_bytes':16*actual,'approx_forward_flops_per_prefix':flops,'mean_prefix_tokens':t,'forward_batch':min(batch,len(rows)),'forward_batch_ms':elapsed*1000,'prefixes_per_second':min(batch,len(rows))/elapsed,'peak_allocated_bytes_forward_and_backward':peak,'ranks':ranks,'initial_sft_loss':float(loss.item()),'gradient_flow':grads,'jacobian_transpose_random_unit_logit_probe_l2':jac,'seed':seed,'device':str(device)}
    del model,loss
    if device.type in ('cuda','xpu') and hasattr(backend,'empty_cache'): backend.empty_cache()
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--in',dest='src',required=True); p.add_argument('--sample',type=int,default=4096,help='uniform sample for data statistics (default 4096)'); p.add_argument('--probe-sample',type=int,default=512,help='maximum sampled records for neural probes (default 512)'); p.add_argument('--dim',type=int,default=768); p.add_argument('--layers',type=int,default=12); p.add_argument('--candidates',help='comma separated DIMxLAYERS, e.g. 256x6,512x8,768x12'); p.add_argument('--device',default='auto',choices=['auto','cpu','cuda','xpu','mps']); p.add_argument('--tokenizer',default=str(DEFAULT_TOKENIZER)); p.add_argument('--batch',type=int,default=8); p.add_argument('--grad-batch',type=int,default=2); p.add_argument('--repeats',type=int,default=3); p.add_argument('--seed',type=int,default=42); p.add_argument('--out',default='capacity.json'); p.add_argument('--data-only',action='store_true',help='skip all neural probes; requires only numpy and python-chess'); p.add_argument('--version',action='version',version=VERSION); a=p.parse_args()
    if min(a.sample,a.probe_sample,a.batch,a.grad_batch,a.repeats)<1: p.error('sample, batch and repeats must be positive')
    try:
        candidates=[tuple(map(int,x.lower().split('x'))) for x in a.candidates.split(',')] if a.candidates else [(a.dim,a.layers)]
        if any(d<16 or d%16 or l<1 for d,l in candidates): raise ValueError('dimension must be a positive multiple of 16 (even RoPE head dimension); layers positive')
        if Path(a.src).resolve()==Path(a.out).resolve(): raise ValueError('output must not overwrite input')
        rows,n,digest=sample_file(a.src,a.sample,a.seed); stats=data_stats(rows); report={'version':VERSION,'dataset':str(Path(a.src).resolve()),'dataset_sha256':digest,'dataset_records':n,'seed':a.seed,'data':stats,'candidates':[],'limitations':['No training or optimizer steps; random initialization diagnostics are not Elo or capacity bounds.','Latency measures batched prefix forward only, not UCI legal ranking.','FLOPs are approximate dense causal forward; memory excludes optimizer in measured peak.']}
        if not a.data_only:
            tok=load_tokenizer(a.tokenizer); dev=device_for(a.device)
            for d,l in candidates:
                print(f'Probe {d}x{l} on {dev}',file=sys.stderr,flush=True)
                result=probe(rows[:a.probe_sample],tok,d,l,dev,a.batch,a.grad_batch,a.seed,a.repeats); report['candidates'].append(result)
                print(f'{d}x{l}: {result["parameters"]:,} params | {result["prefixes_per_second"]:.2f} prefix/s | loss={result["initial_sft_loss"]:.4f}',file=sys.stderr)
        dest=Path(a.out); dest.parent.mkdir(parents=True,exist_ok=True); tmp=dest.with_name(dest.name+'.tmp'); tmp.write_text(json.dumps(report,indent=2,allow_nan=False),encoding='utf-8'); tmp.replace(dest); print(f'Report: {dest.resolve()}')
    except (ValueError,OSError,RuntimeError,ImportError) as exc: p.exit(1,f'capacity: {exc}\n')
if __name__=='__main__': main()
