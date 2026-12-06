"""MiniMind-RAG v0.1.21: permutation-equivariant shared candidate scorer.
The prior and residual are dimensionless preference logits, NOT centipawns.
"""
import math
import torch
from torch import nn
from RAG_common import ROOT, fen_key
from RAG_policy import CONFIG, VOCAB, MOVE, MAX_K, signature as old_signature, model_factory as old_factory

VERSION='0.1.21'
OBJECTIVE='rag-shared-residual-preference-v1'
DEFAULT_CHECKPOINTS=ROOT/'assets/checkpoints/rag_residual'
CP_SCALE=100.0
MAX_DELTA=2.0
RANK_EPS=0.05
FEATURES=8


def signature(tok):
    return dict(architecture=CONFIG.copy(),tokenizer_sha256=old_signature(tok)['tokenizer_sha256'],
                objective=OBJECTIVE,max_k=MAX_K,cp_scale=CP_SCALE,max_delta=MAX_DELTA,
                rank_epsilon=RANK_EPS,features=FEATURES,sequence='bos-fen-move-uci-choose-v1')


def encode_candidate(tok,fen,move):
    if not MOVE.fullmatch(move): raise ValueError('invalid UCI move: '+str(move))
    key=fen_key({'fen':fen})
    ids=tok.encode('<s>'+key+'<move>'+move+'<choose>',add_special_tokens=False)
    if 0 in ids or len(ids)>CONFIG['max_position_embeddings'] or ids[-1]!=VOCAB['<choose>']:
        raise ValueError('invalid residual candidate encoding')
    expected=[1]+tok.encode(key,add_special_tokens=False)+[VOCAB['<move>'],VOCAB[move[:2]],VOCAB[move[2:4]]]
    if len(move)==5: expected.append(VOCAB[move[4]])
    if ids!=expected+[VOCAB['<choose>']]: raise ValueError('candidate token segmentation mismatch')
    return ids


def score_value(row):
    """Bounded CP utility; mate bands separated from all finite CP scores."""
    if row.get('lowerbound') or row.get('upperbound'): return None
    m=row.get('mate'); cp=row.get('cp')
    if isinstance(m,int) and not isinstance(m,bool) and m!=0:
        return (24.0-min(abs(m),100)*.05) if m>0 else (-24.0+min(abs(m),100)*.05)
    if m is None and isinstance(cp,(int,float)) and not isinstance(cp,bool) and math.isfinite(cp):
        return max(-12.,min(12.,cp/CP_SCALE))
    return None


def prior_features(candidates):
    """Associate rank/score with move, never with input slot. Rank-one is the initial winner.
    If a provider supplies inconsistent scores, preserve its ranking and expose the score features.
    Unscored/bounded rows get a rank-only prior; callers can bypass the neural model.
    """
    if not 1<=len(candidates)<=MAX_K: raise ValueError('invalid K')
    ranks=[r.get('rank') for r in candidates]
    if sorted(ranks)!=list(range(1,len(candidates)+1)) or len({r['move'] for r in candidates})!=len(candidates):
        raise ValueError('invalid candidate ranks/moves')
    first=next(r for r in candidates if r['rank']==1); best=score_value(first)
    priors=[]; features=[]
    for r in candidates:
        rank=r['rank']; v=score_value(r)
        gap=max(0.,best-v) if best is not None and v is not None else .5*(rank-1)
        prior=-min(48.,gap)-RANK_EPS*(rank-1)
        m=r.get('mate'); cp=r.get('cp'); known=float(v is not None)
        cpval=max(-12.,min(12.,float(cp)/CP_SCALE))/12 if known and m is None else 0.
        features.append([(rank-1)/max(1,len(candidates)-1),cpval,min(48.,gap)/48,
                         float(known and m is not None and m>0),float(known and m is not None and m<0),
                         min(abs(m),100)/100 if known and m is not None else 0.,known,float(bool(r.get('lowerbound') or r.get('upperbound')))])
        priors.append(prior)
    return priors,features


class SharedScorer(nn.Module):
    def __init__(self,backbone=None):
        super().__init__()
        # Use the existing MiniMind transformer body; no C1..C16 output vocabulary.
        self.backbone=old_factory().model if backbone is None else backbone
        self.head=nn.Sequential(nn.Linear(CONFIG['hidden_size']+FEATURES,128),nn.SiLU(),nn.Linear(128,1))
        nn.init.zeros_(self.head[-1].weight); nn.init.zeros_(self.head[-1].bias)
    def forward(self,x,mask,lengths,features,prior):
        hidden,_,_=self.backbone(input_ids=x,attention_mask=mask,use_cache=False)
        h=hidden[torch.arange(x.size(0),device=x.device),lengths-1]
        delta=MAX_DELTA*torch.tanh(self.head(torch.cat((h.float(),features.float()),dim=-1)).squeeze(-1))
        return prior.float()+delta,delta


def model_factory(): return SharedScorer()


def load_checkpoint(path,tok,ck=None):
    if ck is None: ck=torch.load(path,map_location='cpu',weights_only=True)
    if ck.get('model_signature')!=signature(tok): raise ValueError('incompatible residual checkpoint; old C1..C5 weights cannot be resumed')
    model=model_factory(); model.load_state_dict(ck['model_state_dict'],strict=True)
    return model,ck


def prepare(fen,candidates,tok):
    prior,features=prior_features(candidates)
    return dict(moves=[r['move'] for r in candidates],ranks=[r['rank'] for r in candidates],
                ids=[encode_candidate(tok,fen,r['move']) for r in candidates],prior=prior,features=features)


def collate(examples,device):
    """Flat sequences, no padded candidate sequences; pad only token lengths."""
    ids=[s for e in examples for s in e['ids']]; lengths=[len(s) for s in ids]; width=max(lengths)
    x=torch.tensor([s+[3]*(width-len(s)) for s in ids],dtype=torch.long,device=device)
    lens=torch.tensor(lengths,device=device)
    mask=(torch.arange(width,device=device)[None,:]<lens[:,None]).long()
    features=torch.tensor([v for e in examples for v in e['features']],dtype=torch.float32,device=device)
    prior=torch.tensor([v for e in examples for v in e['prior']],dtype=torch.float32,device=device)
    return x,mask,lens,features,prior


def score_batch(model,examples,device):
    z,d=model(*collate(examples,device))
    counts=[len(e['moves']) for e in examples]
    return z.split(counts),d.split(counts)


def prediction(example,z,d):
    vals=z.detach().float().cpu().tolist(); delta=d.detach().float().cpu().tolist()
    if not all(math.isfinite(v) for v in vals+delta): raise ValueError('nonfinite residual prediction')
    p=z.detach().float().softmax(0).cpu().tolist(); moves=example['moves']; ranks=example['ranks']
    order=sorted(range(len(moves)),key=lambda i:(-vals[i],ranks[i],moves[i]))
    i=order[0]
    return dict(move=moves[i],p=dict(zip(moves,p)),slot=i+1,provider_rank=ranks[i],
                order=[moves[j] for j in order],prior=dict(zip(moves,example['prior'])),
                delta=dict(zip(moves,delta)),logits=dict(zip(moves,vals)))


def rank_candidates(model,tok,fen,candidates,device):
    example=prepare(fen,candidates,tok)
    # No evidence of reliability for unscored candidates or other score conventions.
    # A single candidate is forced; no model call needed. Emergency/unscored: preserve order.
    if len(candidates)==1 or any(score_value(r) is None for r in candidates):
        z=torch.tensor(example['prior']); d=torch.zeros_like(z)
        p=prediction(example,z,d)
        # Explicit rank fallback, not a learned probability.
        p['order']=[r['move'] for r in sorted(candidates,key=lambda r:r['rank'])]; p['move']=p['order'][0]
        p['provider_rank']=1; p['applied']=False
        return p
    with torch.inference_mode():
        z,d=score_batch(model,[example],device); p=prediction(example,z[0],d[0]); p['applied']=True
    return p
