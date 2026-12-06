"""Shared MiniMind-RAG v0.1.14 training/inference contract."""
import hashlib
import json
import re
from pathlib import Path
from RAG_common import ROOT, fen_key

VERSION = '0.1.14'
DEFAULT_TOKENIZER = ROOT/'assets'/'rag_tokenizer'
BASE = list(dict.fromkeys(['<unk>','<s>','</s>','<pad>']+list('PNBRQKpnbrqk.wbKQkq-abcdefgh12345678 ')+[c+r for c in 'abcdefgh' for r in '12345678']+['<move>']))
IDS = [f'<C{i}>' for i in range(1,17)]
SPECIAL = ['<rag>','</rag>','<choose>']+IDS
TOKENS = BASE+SPECIAL
TOKENS += [f'<reserved{i}>' for i in range(160-len(TOKENS))]
VOCAB = dict(zip(TOKENS,range(160)))
MAX_K = len(IDS)
CONFIG = dict(vocab_size=160,hidden_size=256,num_hidden_layers=4,num_attention_heads=8,num_key_value_heads=4,max_position_embeddings=256,use_moe=False,bos_token_id=1,eos_token_id=2,pad_token_id=3)
MOVE = re.compile(r'[a-h][1-8][a-h][1-8][qrbn]?\Z')
TEMPLATE = "{% for message in messages %}{% if message['role'] == 'user' %}<s>{{ message['content'] }}<choose>{% elif message['role'] == 'assistant' %}{{ message['content'] }}</s>{% endif %}{% endfor %}"


def context(fen,moves):
    fen=fen_key({'fen':fen})
    if not 1<=len(moves)<=MAX_K or len(set(moves))!=len(moves) or any(not isinstance(m,str) or not MOVE.fullmatch(m) for m in moves):
        raise ValueError('invalid candidate list (1..16 distinct UCI moves required)')
    return fen+'<rag>'+''.join(c+m for c,m in zip(IDS,moves))+'</rag>'


def prefix_ids(tok,fen,moves):
    ids=tok.encode('<s>'+context(fen,moves)+'<choose>',add_special_tokens=False)
    if 0 in ids or len(ids)>=CONFIG['max_position_embeddings'] or ids[-1]!=VOCAB['<choose>']:
        raise ValueError('invalid RAG context encoding')
    return ids


def build_tokenizer():
    from tokenizers import Tokenizer,Regex,models,pre_tokenizers,decoders
    from transformers import PreTrainedTokenizerFast
    raw=Tokenizer(models.WordLevel(vocab=VOCAB,unk_token='<unk>'))
    raw.pre_tokenizer=pre_tokenizers.Split(Regex(r'[a-h][1-8]|.'),behavior='isolated')
    raw.decoder=decoders.Fuse()
    tok=PreTrainedTokenizerFast(tokenizer_object=raw,unk_token='<unk>',bos_token='<s>',eos_token='</s>',pad_token='<pad>',additional_special_tokens=['<move>']+TOKENS[100:],model_max_length=256,clean_up_tokenization_spaces=False)
    tok.chat_template=TEMPLATE
    verify_tokenizer(tok)
    return tok


def verify_tokenizer(tok):
    if not tok.is_fast or tok.get_vocab()!=VOCAB or tok.chat_template!=TEMPLATE or (tok.unk_token_id,tok.bos_token_id,tok.eos_token_id,tok.pad_token_id)!=(0,1,2,3):
        raise ValueError('incompatible RAG tokenizer')
    fen='rnbqkbnrpppppppp'+'.'*32+'PPPPPPPPRNBQKBNR w KQkq -'
    moves=['e2e4','g1f3','a7a8q']
    expected=[1]+[VOCAB[c] for c in fen]+[VOCAB['<rag>']]
    for c,m in zip(IDS,moves):
        expected += [VOCAB[c],VOCAB[m[:2]],VOCAB[m[2:4]]]+([VOCAB[m[4]]] if len(m)==5 else [])
    expected += [VOCAB['</rag>'],VOCAB['<choose>']]
    if prefix_ids(tok,fen,moves)!=expected or any(tok.encode(c,add_special_tokens=False)!=[VOCAB[c]] for c in IDS):
        raise ValueError('tokenizer segmentation mismatch')


def load_tokenizer(path=DEFAULT_TOKENIZER):
    from transformers import PreTrainedTokenizerFast
    path=Path(path).resolve()
    if not (path/'tokenizer.json').is_file(): raise ValueError(f'RAG tokenizer missing: {path}; run RAG_tokenizer.py')
    tok=PreTrainedTokenizerFast.from_pretrained(str(path),local_files_only=True)
    verify_tokenizer(tok)
    return tok


def signature(tok):
    obj=json.loads(tok.backend_tokenizer.to_str()); obj.pop('padding',None); obj.pop('truncation',None)
    digest=hashlib.sha256(json.dumps([obj,tok.chat_template],sort_keys=True).encode()).hexdigest()
    return dict(architecture=CONFIG.copy(),tokenizer_sha256=digest,objective='rag-candidate-id-masked-ce-v1',max_k=MAX_K)


def model_factory():
    from model_minimind import MiniMindConfig,MiniMindForCausalLM
    return MiniMindForCausalLM(MiniMindConfig(**CONFIG))


def load_weights(model,path,tok):
    import torch
    ck=torch.load(path,map_location='cpu',weights_only=True)
    if ck.get('model_signature')!=signature(tok): raise ValueError('incompatible RAG checkpoint')
    model.load_state_dict(ck['model_state_dict'],strict=True)
    return ck


def device_for(name):
    import torch
    available={'cpu':True,'cuda':torch.cuda.is_available(),'xpu':hasattr(torch,'xpu') and torch.xpu.is_available(),'mps':hasattr(torch.backends,'mps') and torch.backends.mps.is_available()}
    if name=='auto': name=next(k for k in ('cuda','xpu','mps','cpu') if available[k])
    if not available.get(name): raise ValueError(f'device unavailable: {name}')
    return torch.device(name)


def masked_logits(model,x,mask,lengths,counts):
    import torch
    out=model(input_ids=x,attention_mask=mask,use_cache=False).logits
    z=out[torch.arange(x.shape[0],device=x.device),lengths-1][:,[VOCAB[c] for c in IDS]].float()
    return z.masked_fill(torch.arange(MAX_K,device=x.device)[None,:]>=counts[:,None],float('-inf'))


def rank_candidates(model,tok,fen,moves,device):
    import torch
    ids=prefix_ids(tok,fen,moves)
    with torch.inference_mode():
        x=torch.tensor([ids],device=device); mask=torch.ones_like(x)
        z=masked_logits(model,x,mask,torch.tensor([len(ids)],device=device),torch.tensor([len(moves)],device=device))
        p=z.softmax(-1)[0,:len(moves)].cpu().tolist()
    return sorted(zip(moves,p),key=lambda item:-item[1])
