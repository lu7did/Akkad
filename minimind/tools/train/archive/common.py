"""MiniMind training pipeline v0.1.0; shared legacy tokenizer and model factory."""
import sys, time, json, os
from pathlib import Path
import chess
VERSION='0.1.0'
class ChessTokenizer:
    def __init__(self):
        self.vocab={'<PAD>':0,'<BOS>':1,'<EOS>':2}
        squares=[chess.square_name(i) for i in range(64)]
        for a in squares:
            for b in squares:
                if a==b: continue
                self.vocab[a+b]=len(self.vocab)
                if (a[1],b[1]) in [('7','8'),('2','1')]:
                    for p in 'qrbn': self.vocab[a+b+p]=len(self.vocab)
        self.inv_vocab={v:k for k,v in self.vocab.items()}
    @property
    def vocab_size(self): return len(self.vocab)
    def encode(self,moves): return [1]+[self.vocab[m] for m in moves]

def model_factory():
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
    from model_minimind import MiniMindConfig, MiniMindForCausalLM
    return MiniMindForCausalLM(MiniMindConfig(vocab_size=ChessTokenizer().vocab_size,hidden_size=384,num_hidden_layers=8,num_attention_heads=8,max_position_embeddings=512,use_moe=False))

def device_for(name):
    import torch
    if name!='auto': return torch.device(name)
    for k in ('cuda','xpu'):
        if hasattr(torch,k) and getattr(torch,k).is_available(): return torch.device(k)
    if torch.backends.mps.is_available(): return torch.device('mps')
    return torch.device('cpu')

class Progress:
    def __init__(self,label,total): self.label=label; self.total=total; self.last=0
    def show(self,n,metric='',force=False):
        now=time.monotonic()
        if not force and n!=self.total and now-self.last<0.2: return
        self.last=now; f=min(1,n/max(1,self.total)); k=int(f*28)
        s=f'{self.label:18s} [{"#"*k}{"-"*(28-k)}] {100*f:6.2f}% {n:12,d}/{self.total:12,d} {metric:>24s}'
        print('\r'+s,end='\n' if n==self.total else '',flush=True)

def write_record(out,tok,moves):
    out.write(json.dumps({'tokens':tok.encode(moves)+[2]},separators=(',',':'))+'\n')

def same_path(a,b):
    if Path(a).resolve()==Path(b).resolve(): raise ValueError('Input and output must differ')
