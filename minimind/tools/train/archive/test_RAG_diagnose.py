"""Tests for diagnostics; real project tokenizer/model test is optional if deps absent."""
import argparse
import json
import math
import random
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import RAG_diagnose as d

FEN='rnbqkbnrpppppppp'+'.'*32+'PPPPPPPPRNBQKBNR w KQkq -'
MOVES=['e2e4','d2d4','g1f3']

def score(m,rank,cp,depth=18):
    return dict(move=m,rank=rank,cp=cp,mate=None,depth=depth,analysis='multipv',lowerbound=False,upperbound=False)

def raw():
    return dict(fen=FEN,teacher=dict(perspective='side_to_move',turn='w',best_move=MOVES[0],requested_depth=18,timeout_ms=20000,engine='sf',candidates=[score(m,i+1,c) for i,(m,c) in enumerate(zip(MOVES,[100,90,-200]))]))

def cache():
    moves=[MOVES[1],MOVES[0],MOVES[2]]
    return dict(fen=FEN,moves=moves,retrieval=[score(m,i+1,c,8) for i,(m,c) in enumerate(zip(moves,[50,40,-100]))],target=MOVES[0],covered=True,teacher_extra=[])

class Legal(list):
    def count(self): return len(self)
class Move:
    def __init__(self,m): self.m=m
    def uci(self): return self.m
class Board:
    legal_moves=Legal(Move(m) for m in MOVES)
    def fen(self,**kwargs): return 'rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1'

class Test(unittest.TestCase):
    def row(self):
        with patch.object(d,'parse_board',return_value=Board()): return d.inspect_row(FEN,raw(),cache(),3)
    def test_contract_and_baselines(self):
        r=self.row(); p=dict(move=MOVES[0],p={MOVES[0]:.6,MOVES[1]:.3,MOVES[2]:.1},slot=2)
        m,detail=d.evaluate([r],[p]); self.assertEqual(m['global_best']['neural'],1); self.assertEqual(m['global_best']['first'],0); self.assertAlmostEqual(m['global_best']['random'],1/3); self.assertEqual(m['paired_cp']['first'],10); self.assertEqual(m['paired_cp']['neural'],0); self.assertAlmostEqual(m['all_candidate_cp']['random'],310/3); self.assertAlmostEqual(m['uniform_loss'],math.log(3)); self.assertEqual(detail[0]['first'],MOVES[1]); self.assertEqual(d.metadata([r])['teacher_deeper'],1)
    def test_wrong_target_and_pov(self):
        with patch.object(d,'parse_board',return_value=Board()):
            c=cache(); c['target']=MOVES[1]
            with self.assertRaisesRegex(ValueError,'cached target'): d.inspect_row(FEN,raw(),c,3)
            t=raw(); t['teacher']['turn']='b'
            with self.assertRaisesRegex(ValueError,'POV'): d.inspect_row(FEN,t,cache(),3)
    def test_missing_teacher_move_and_scores(self):
        with patch.object(d,'parse_board',return_value=Board()):
            c=cache(); c['moves']=[MOVES[1],MOVES[2]]; c['retrieval']=[score(m,i+1,0,8) for i,m in enumerate(c['moves'])]; c.pop('target'); c.pop('covered'); t=raw(); t['teacher']['candidates'].pop()
            r=d.inspect_row(FEN,t,c,2); self.assertFalse(r['covered']); self.assertIsNone(r['target']); p=dict(move=MOVES[1],p={MOVES[1]:.5,MOVES[2]:.5},slot=1)
            m,_=d.evaluate([r],[p]); self.assertEqual(m['global_best']['random'],0); self.assertEqual(m['available_target']['n'],0); self.assertEqual(m['paired_cp']['n'],1); self.assertEqual(m['all_candidate_cp']['n'],0)
    def test_bounds_and_mate(self):
        r=self.row(); r['scores'][MOVES[1]]['lowerbound']=True
        m,_=d.evaluate([r],[dict(move=MOVES[0],p={m:1/3 for m in MOVES},slot=1)]); self.assertEqual(m['paired_cp']['n'],0)
        r=self.row(); r['scores'][MOVES[1]].update(cp=None,mate=-3)
        m,_=d.evaluate([r],[dict(move=MOVES[1],p={m:1/3 for m in MOVES},slot=1)]); self.assertEqual(m['paired_mate_outcomes']['neural']['cp->losing_mate'],1); self.assertEqual(m['paired_cp']['n'],0)
    def test_cache_and_duplicate(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); (root/'data').mkdir(); src=root/'train.jsonl'; src.write_text(json.dumps(raw())+'\n'); eng=root/'sf'; eng.write_bytes(b'sf')
            a=SimpleNamespace(engine=str(eng),engine_sha256=d.digest_file(eng),depth=8,timeout=10000,k=3)
            key=d.hashlib.sha256(json.dumps([d.digest_file(src),a.engine,a.engine_sha256,a.depth,a.timeout,a.k,d.POLICY_VERSION]).encode()).hexdigest()[:24]
            cp=root/'data'/f'RAG_retrieval_{key}.jsonl'; cp.write_text(json.dumps(cache())+'\n'); before=cp.read_bytes()
            with patch.object(d,'ROOT',root):
                items,info=d.cache_for(src,d.read_rows(src),a); self.assertEqual(info['provenance'],'exact_trainer_cache_key'); self.assertEqual(items[FEN]['target'],MOVES[0]); self.assertEqual(cp.read_bytes(),before)
            src.write_text(json.dumps(raw())+'\n'+json.dumps(raw())+'\n')
            with self.assertRaisesRegex(ValueError,'duplicate FEN'): d.read_rows(src)
    def test_verdict(self):
        m=dict(positions=100,teacher_bound=0,target_bound=0,teacher_deeper=100,contradictions=0)
        r=dict(complete=True,contract=dict(passed=True),contract_failures={},memorization={'fixed':dict(passed=True),'shuffled':dict(passed=True)},metadata={k:m.copy() for k in ('train','validate','audit')},cache={'train':dict(provenance='exact_trainer_cache_key')},evaluation={'validate':{'global_best':{'oracle':.95,'first':.65}}})
        self.assertEqual(d.verdict(r)['status'],'GO_100K_CONTROLLED'); r['evaluation']['validate']['global_best']['first']=.93; self.assertEqual(d.verdict(r)['status'],'HOLD_LOW_HEADROOM'); r['memorization']['shuffled']['passed']=False; self.assertEqual(d.verdict(r)['status'],'HOLD_LEARNABILITY_SHUFFLED'); r['complete']=False; self.assertEqual(d.verdict(r)['status'],'BLOCK_INTEGRITY')
    def test_torch_diagnostic_paths(self):
        import torch
        torch.set_num_threads(1)
        import re
        class Tok:
            def encode(self,s,add_special_tokens=False):
                return [d.VOCAB[t] for t in re.findall(r'<[^>]+>|[a-h][1-8]|.',s)]
        class Model(torch.nn.Module):
            def __init__(self):
                super().__init__(); self.emb=torch.nn.Embedding(160,16); self.head=torch.nn.Linear(16,160)
            def forward(self,input_ids,attention_mask,**kw):
                hidden=(self.emb(input_ids)*attention_mask[...,None]).cumsum(dim=1); return SimpleNamespace(logits=self.head(hidden))
        row=self.row(); rows=[row]; tok=Tok(); dev=torch.device('cpu'); model=Model()
        with patch.object(d,'parse_board',return_value=Board()):
            result=d.contract_checks(model,tok,dev,rows,42); self.assertTrue(result['passed'])
            pred=d.predict(model,tok,dev,rows,1,d.play_order,'Test'); self.assertAlmostEqual(sum(pred[0]['p'].values()),1,places=5)
            a=SimpleNamespace(seed=42,steps=2,batch=1,lr=.003)
            with patch.object(d,'model_factory',Model):
                for mode in (False,True):
                    result=d.probe_model(tok,dev,rows,a,mode); self.assertTrue(result['steps']<=2); self.assertTrue(all(v>0 for v in result['weight_delta_l2'].values())); self.assertTrue(all(v['finite'] for v in result['gradient_after_clip_first_step'].values()))
            result=d.shallow_probe(rows,{'valid':rows}); self.assertEqual(result['valid']['n'],1)
    def test_real_hf_model_if_available(self):
        try: import transformers, tokenizers, chess
        except ImportError: self.skipTest('real HF/chess dependencies unavailable')
        from RAG_policy import build_tokenizer
        import torch
        torch.set_num_threads(1); tok=build_tokenizer(); model=d.model_factory(); dev=torch.device('cpu'); row=self.row()
        with patch.object(d,'parse_board',return_value=Board()): self.assertTrue(d.contract_checks(model,tok,dev,[row],42)['passed'])

if __name__=='__main__': unittest.main()
