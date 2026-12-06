"""Exact cached nanoGPT inference using the pinned upstream weights/modules.

The prompt is prefilled once. Each suffix consumes all its input tokens in one
causal block. The final newline is a target, never an input for that prediction.
No weights are copied/changed. Cache lifetime is one scoring call/position.
"""
import math
import time
from collections import defaultdict


def checkpoint(deadline, stop):
    if (stop is not None and stop.is_set()) or (deadline is not None and time.monotonic() >= deadline):
        raise TimeoutError('LLM deadline/cancelled')


def forward_cached(model, ids, past=None):
    import torch
    from torch.nn import functional as F
    b, t = ids.shape
    offset = 0 if past is None else past[0][0].size(-2)
    if t < 1 or offset + t > model.config.block_size:
        raise ValueError('cached context exceeds checkpoint block size')
    tr = model.transformer
    pos = torch.arange(offset, offset+t, device=ids.device, dtype=torch.long)
    x = tr.drop(tr.wte(ids) + tr.wpe(pos))
    present = []
    # SDPA is_causal=True on a non-square matrix is NOT the needed offset mask.
    # A suffix token at absolute position offset+i sees keys 0..offset+i.
    mask = None if past is None else (torch.arange(offset+t, device=ids.device)[None, :] <= pos[:, None])
    for i, block in enumerate(tr.h):
        attn = block.attn
        z = block.ln_1(x)
        q,k,v = attn.c_attn(z).split(attn.n_embd, dim=2)
        def heads(a):
            return a.view(b,t,attn.n_head,attn.n_embd//attn.n_head).transpose(1,2)
        q,k,v = heads(q),heads(k),heads(v)
        if past is not None:
            pk,pv = past[i]
            k = torch.cat((pk.expand(b,-1,-1,-1), k), dim=-2)
            v = torch.cat((pv.expand(b,-1,-1,-1), v), dim=-2)
        y = F.scaled_dot_product_attention(q,k,v,attn_mask=mask,dropout_p=0.,is_causal=past is None)
        y = y.transpose(1,2).contiguous().view(b,t,attn.n_embd)
        x = x + attn.resid_dropout(attn.c_proj(y))
        x = x + block.mlp(block.ln_2(x))
        present.append((k,v))
    return model.lm_head(tr.ln_f(x)), tuple(present)


def cached_scores(backend, fen, moves, deadline=None, stop=None):
    import torch
    if not moves or len(set(moves)) != len(moves):
        raise ValueError('empty/duplicate move list')
    if backend.model.training:
        raise ValueError('KV cache requires eval mode')
    groups = defaultdict(list)
    prefix = None
    for m in moves:
        p,s = backend.ids(fen,m)
        if prefix is None: prefix = p
        if p != prefix or not s: raise ValueError('inconsistent prefix/suffix')
        groups[len(s)].append((m,s))
    result = {}
    with torch.inference_mode():
        checkpoint(deadline,stop)
        initial, past = forward_cached(backend.model, torch.tensor([prefix], device=backend.device, dtype=torch.long))
        first = initial[0,-1].float().log_softmax(-1)
        del initial
        for length,group in groups.items():
            for i in range(0,len(group),backend.batch):
                checkpoint(deadline,stop)
                part = group[i:i+backend.batch]
                labels = torch.tensor([s for _,s in part],device=backend.device,dtype=torch.long)
                lp = first[labels[:,0]]
                if length>1:
                    logits, present = forward_cached(backend.model, labels[:,:-1], past)
                    lp = lp + logits.float().log_softmax(-1).gather(-1,labels[:,1:].unsqueeze(-1)).squeeze(-1).sum(-1)
                    del logits,present
                vals = lp.cpu().tolist()
                if not all(math.isfinite(v) for v in vals): raise ValueError('nonfinite cached sequence score')
                result.update((m,v) for (m,_),v in zip(part,vals))
        checkpoint(deadline,stop)
    return result
