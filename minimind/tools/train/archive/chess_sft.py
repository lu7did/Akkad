"""Shared positional MiniMind SFT contract. No legacy vocabulary is reused."""
import hashlib
import json
import re
import sys
from pathlib import Path

VERSION = '0.1.10'
ROOT = Path(__file__).resolve().parents[2]
DEFAULT_TOKENIZER = ROOT / 'assets' / 'chess_tokenizer'
SPECIAL = ['<unk>', '<s>', '</s>', '<pad>']
SYMBOLS = 'PNBRQKpnbrqk.wbKQkq-abcdefgh12345678 '
SQUARES = [c+f for c in 'abcdefgh' for f in '12345678']
VOCAB = {t:i for i,t in enumerate(dict.fromkeys(SPECIAL+list(SYMBOLS)+SQUARES+['<move>']))}
CONFIG = dict(vocab_size=100, hidden_size=768, num_hidden_layers=12,
              num_attention_heads=8, num_key_value_heads=4, max_position_embeddings=128,
              use_moe=False, bos_token_id=1, eos_token_id=2, pad_token_id=3)
TEMPLATE = "{% for message in messages %}{% if message['role'] == 'user' %}<s>{{ message['content'] }}<move>{% elif message['role'] == 'assistant' %}{{ message['content'] }}</s>{% endif %}{% endfor %}"
MOVE_RE = re.compile(r'[a-h][1-8][a-h][1-8][qrbn]?\Z')
FEN_RE = re.compile(r'[PNBRQKpnbrqk.]{64} [wb] (?:-|K?Q?k?q?) (?:-|[a-h][36])\Z')

def validate_fields(fen, move=None):
    if not isinstance(fen,str) or not FEN_RE.fullmatch(fen) or not fen.split(' ')[2]:
        raise ValueError('invalid four-field expanded FEN')
    if move is not None and (not isinstance(move,str) or not MOVE_RE.fullmatch(move) or move[:2]==move[2:4]):
        raise ValueError('invalid UCI move')

def fields(record):
    c=record['conversations']
    if not isinstance(c,list) or len(c)!=2 or [m['role'] for m in c]!=['user','assistant']:
        raise ValueError('expected exactly one user and assistant message')
    fen,move=c[0]['content'],c[1]['content']
    if not isinstance(move,str): raise ValueError('invalid UCI content')
    validate_fields(fen,move)
    return fen,move

def expand_board(board):
    placement,turn,castle,ep,*_=board.fen(en_passant='fen').split()
    return ''.join('.'*int(c) if c.isdigit() else c for c in placement if c!='/')+f' {turn} {castle} {ep}'

def board_from_expanded(fen):
    import chess
    validate_fields(fen)
    layout,turn,castle,ep=fen.split()
    ranks=[]
    for i in range(0,64,8):
        ranks.append(re.sub(r'\.+',lambda m:str(len(m.group())),layout[i:i+8]))
    board=chess.Board('/'.join(ranks)+f' {turn} {castle} {ep} 0 1')
    if not board.is_valid(): raise ValueError('invalid board')
    return board

def build_tokenizer():
    from tokenizers import Tokenizer,Regex,models,pre_tokenizers,decoders
    from transformers import PreTrainedTokenizerFast
    assert len(VOCAB)==100
    raw=Tokenizer(models.WordLevel(vocab=VOCAB,unk_token='<unk>'))
    raw.pre_tokenizer=pre_tokenizers.Split(Regex(r'[a-h][1-8]|.'),behavior='isolated')
    raw.decoder=decoders.Fuse()
    tok=PreTrainedTokenizerFast(tokenizer_object=raw,unk_token='<unk>',bos_token='<s>',eos_token='</s>',pad_token='<pad>',additional_special_tokens=['<move>'],model_max_length=128,clean_up_tokenization_spaces=False)
    tok.chat_template=TEMPLATE
    return tok

def tokenizer_fingerprint(tok):
    backend=json.loads(tok.backend_tokenizer.to_str())
    # Padding/truncation are runtime state, not vocabulary semantics.
    backend.pop('padding',None); backend.pop('truncation',None)
    return hashlib.sha256(json.dumps({'backend':backend,'template':tok.chat_template,'special':tok.special_tokens_map},sort_keys=True,ensure_ascii=True).encode()).hexdigest()

def load_tokenizer(path=DEFAULT_TOKENIZER):
    from transformers import AutoTokenizer
    tok=AutoTokenizer.from_pretrained(str(path),local_files_only=True,use_fast=True)
    verify_tokenizer(tok)
    return tok

def prefix_ids(tok,fen):
    validate_fields(fen)
    ids=tok.encode('<s>'+fen+'<move>',add_special_tokens=False)
    if tok.unk_token_id in ids or ids[0]!=1 or ids[-1]!=99 or len(ids)>124: raise ValueError('invalid position encoding')
    return ids

def move_ids(tok,move):
    if not MOVE_RE.fullmatch(move): raise ValueError('invalid UCI')
    ids=tok.encode(move,add_special_tokens=False)
    expected=[VOCAB[move[:2]],VOCAB[move[2:4]]]+([VOCAB[move[4]]] if len(move)==5 else [])
    if ids!=expected: raise ValueError('unexpected move tokenization')
    return ids+[tok.eos_token_id]

def encode_example(tok,fen,move):
    validate_fields(fen,move)
    prefix=prefix_ids(tok,fen); suffix=move_ids(tok,move)
    ids=prefix+suffix
    if len(ids)>CONFIG['max_position_embeddings']: raise ValueError('sequence exceeds context')
    return ids,[-100]*len(prefix)+suffix

def verify_tokenizer(tok):
    if not tok.is_fast or len(tok)!=100 or tok.get_vocab()!=VOCAB or tok.chat_template!=TEMPLATE:
        raise ValueError('tokenizer incompatible with positional SFT vocabulary/template')
    if (tok.unk_token_id,tok.bos_token_id,tok.eos_token_id,tok.pad_token_id)!=(0,1,2,3): raise ValueError('invalid special IDs')
    fen='rnbqkbnrpppppppp'+'.'*32+'PPPPPPPPRNBQKBNR w KQkq -'
    layout=fen.split()[0]
    assert tok.encode(layout,add_special_tokens=False)==[VOCAB[c] for c in layout]
    assert tok.encode(' ',add_special_tokens=False)==[VOCAB[' ']]
    for square in SQUARES:
        assert tok.encode(square,add_special_tokens=False)==[VOCAB[square]]
    for move in ['e2e4','g1f3','e1g1','e5d6','e7e8q','a2a1n']:
        ids,labels=encode_example(tok,fen,move)
        assert len([v for v in labels if v!=-100])==len(move)//2+1+(len(move)%2)
        assert tok.decode(move_ids(tok,move)[:-1],skip_special_tokens=False,clean_up_tokenization_spaces=False)==move
        assert tok.apply_chat_template([{'role':'user','content':fen},{'role':'assistant','content':move}],tokenize=False)=='<s>'+fen+'<move>'+move+'</s>'
        assert tok.encode('<s>'+fen+'<move>'+move+'</s>',add_special_tokens=False)==ids
    for turn,ep in [('w','d6'),('b','e3')]:
        f=layout+' '+turn+' - '+ep
        assert VOCAB[ep] in prefix_ids(tok,f)
    assert tok.unk_token_id not in prefix_ids(tok,fen)

def model_factory():
    sys.path.insert(0,str(ROOT / 'src'))
    from model_minimind import MiniMindConfig,MiniMindForCausalLM
    return MiniMindForCausalLM(MiniMindConfig(**CONFIG))

def model_signature(tok):
    return {'architecture':CONFIG.copy(),'tokenizer_sha256':tokenizer_fingerprint(tok),'objective':'fen-uci-sft-v1'}

def load_weights(model,path,tok):
    import torch
    ck=torch.load(path,map_location='cpu',weights_only=True)
    if not isinstance(ck,dict) or ck.get('model_signature')!=model_signature(tok) or 'model_state_dict' not in ck:
        raise ValueError('incompatible or unverified SFT weights; use a v0.1.7 or later compatible checkpoint or best.pt with matching tokenizer')
    model.load_state_dict(ck['model_state_dict'],strict=True)
    return ck

def rank_legal(model,tok,board,moves,device):
    """Exact joint log probability (including EOS), batching trie levels with KV cache.
    Returns [(move, conditional probability over supplied legal moves)] and count of evaluated prefixes.
    """
    import torch
    moves=list(moves)
    if not moves: return [],0
    targets=[tuple(move_ids(tok,m.uci())) for m in moves]
    prefix=prefix_ids(tok,expand_board(board))
    with torch.inference_mode():
        x=torch.tensor([prefix],dtype=torch.long,device=device)
        out=model(input_ids=x,logits_to_keep=1,use_cache=True)
        logp=torch.log_softmax(out.logits[:,-1,:].float(),dim=-1)
        caches=out.past_key_values; parents=[()]; sums={():0.0}; completed={}; nodes=1
        for depth in range(max(map(len,targets))):
            index={p:i for i,p in enumerate(parents)}
            edges=sorted({t[:depth+1] for t in targets if len(t)>depth and t[:depth] in index})
            if not edges: break
            rows=torch.tensor([index[e[:-1]] for e in edges],device=device,dtype=torch.long)
            tokens=torch.tensor([e[-1] for e in edges],device=device,dtype=torch.long)
            increments=logp[rows,tokens].cpu().tolist()
            next_edges=[]; next_rows=[]; next_tokens=[]; next_sums={}
            for e,r,v,inc in zip(edges,rows.cpu().tolist(),tokens.cpu().tolist(),increments):
                score=sums[e[:-1]]+inc
                if e[-1]==tok.eos_token_id: completed[e]=score
                else:
                    next_edges.append(e); next_rows.append(r); next_tokens.append(v); next_sums[e]=score
            if not next_edges: break
            rid=torch.tensor(next_rows,device=device,dtype=torch.long)
            expanded=[(k.index_select(0,rid),v.index_select(0,rid)) for k,v in caches]
            out=model(input_ids=torch.tensor(next_tokens,device=device,dtype=torch.long).unsqueeze(1),past_key_values=expanded,logits_to_keep=1,use_cache=True)
            logp=torch.log_softmax(out.logits[:,-1,:].float(),dim=-1); caches=out.past_key_values
            parents=next_edges; sums=next_sums; nodes+=len(parents)
        scores=torch.tensor([completed[t] for t in targets],dtype=torch.float64)
        if not torch.isfinite(scores).all(): raise RuntimeError('non-finite policy scores')
        probabilities=torch.softmax(scores,dim=0).tolist()
    order=sorted(range(len(moves)),key=lambda i:-probabilities[i])
    return [(moves[i],probabilities[i]) for i in order],nodes

def greedy_move(model,tok,fen,device):
    """Unconstrained autoregressive generation, for legality diagnostics only."""
    import torch
    ids=prefix_ids(tok,fen); answer=[]; cache=None
    with torch.inference_mode():
        for _ in range(4):
            out=model(input_ids=torch.tensor([ids],device=device,dtype=torch.long),past_key_values=cache,logits_to_keep=1,use_cache=True)
            v=int(out.logits[0,-1].argmax()); cache=out.past_key_values
            if v==tok.eos_token_id:
                text=tok.decode(answer,skip_special_tokens=False,clean_up_tokenization_spaces=False)
                return text if MOVE_RE.fullmatch(text) else None
            answer.append(v); ids=[v]
    return None
