#!/usr/bin/env python3
"""Run real Hugging Face tokenizer + local MiniMind integration smoke tests on CPU.
Never changes production weights, config files or datasets.
"""
import tempfile
import sys
import math
import argparse
from chess_sft import (VERSION, CONFIG, VOCAB, SQUARES, build_tokenizer, load_tokenizer,
                       verify_tokenizer, tokenizer_fingerprint, encode_example, prefix_ids,
                       move_ids, expand_board, board_from_expanded, rank_legal)

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--version',action='version',version=VERSION); p.parse_args()
    import chess
    import torch
    import chess_sft
    from train_sft import phase,collate,lr_at
    from torch.utils.data import DataLoader
    torch.set_num_threads(1); torch.manual_seed(42)
    with tempfile.TemporaryDirectory() as tmp:
        tok=build_tokenizer(); verify_tokenizer(tok); tok.save_pretrained(tmp)
        restored=load_tokenizer(tmp); assert tokenizer_fingerprint(tok)==tokenizer_fingerprint(restored)
        all_moves=[a+b for a in SQUARES for b in SQUARES if a!=b]
        promotions=[a+b+p for a in SQUARES for b in SQUARES if (a[1],b[1]) in [('7','8'),('2','1')] for p in 'qrbn']
        for move in all_moves+promotions:
            ids=move_ids(restored,move); assert restored.decode(ids[:-1],clean_up_tokenization_spaces=False)==move
        print(f'PASS actual HF save/reload, {len(all_moves)+len(promotions)} move encodings')
        tok=restored
        # Use a reduced test-only model. Do not touch CONFIG or production files.
        sys.path.insert(0,str(chess_sft.ROOT / 'src'))
        from model_minimind import MiniMindConfig,MiniMindForCausalLM
        model=MiniMindForCausalLM(MiniMindConfig(**{**CONFIG,'hidden_size':32,'num_hidden_layers':2,'num_attention_heads':4,'num_key_value_heads':2})).eval()
        board=chess.Board(); board.push_uci('e2e4'); board.push_uci('e7e5'); fen=expand_board(board)
        assert expand_board(board_from_expanded(fen))==fen
        x,y=encode_example(tok,fen,'g1f3'); assert all(k==-100 for k in y[:-3]); assert y[-3:]==move_ids(tok,'g1f3')
        moves=list(board.legal_moves); ranked,nodes=rank_legal(model,tok,board,moves,torch.device('cpu'))
        prefix=prefix_ids(tok,fen); ref=[]
        with torch.inference_mode():
            for m in moves:
                suffix=move_ids(tok,m.uci()); logits=model(input_ids=torch.tensor([prefix+suffix])).logits[0]
                ref.append(sum(float(torch.log_softmax(logits[len(prefix)-1+j].float(),-1)[v]) for j,v in enumerate(suffix)))
        ref=torch.softmax(torch.tensor(ref,dtype=torch.float64),0).tolist()
        for m,prob in ranked: assert abs(prob-ref[moves.index(m)])<1e-5
        print(f'PASS actual MiniMind KV cache vs full inference, {len(moves)} legal moves, {nodes} prefixes')
        examples=[]
        for m in ['g1f3','f1c4','d2d4','b1c3']:
            assert chess.Move.from_uci(m) in board.legal_moves
            x,y=encode_example(tok,fen,m); examples.append((torch.tensor(x),torch.tensor(y)))
        loader=DataLoader(examples,batch_size=2,collate_fn=collate)
        opt=torch.optim.AdamW(model.parameters(),lr=.0003)
        before={k:v.clone() for k,v in model.state_dict().items()}
        stats,step=phase(model,loader,torch.device('cpu'),1,1,'TEST',opt,2,lambda n:lr_at(n,1,.0003,.00001))
        assert step==1 and math.isfinite(stats['loss']) and any(not torch.equal(v,before[k]) for k,v in model.state_dict().items())
        print('PASS real loss, masked labels, backward and AdamW update')
    print('ALL SFT INTEGRATION SMOKE TESTS PASSED')
if __name__=='__main__': main()
