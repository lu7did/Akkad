"""Offline unit tests + optional real MiniMind/tokenizer integration."""
import importlib.util, math, sys, unittest, tempfile, random, json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
import torch
from torch import nn
from RAG_common import fen_key
from RAG_policy import VOCAB, CONFIG
import RAG_residual as r
from RAG_residual_train import target_distribution, soft_loss, metrics, permutation_check, train_epoch
from RAG_residual_audit import assessment
from types import SimpleNamespace
FEN='rnbqkbnrpppppppp'+'.'*32+'PPPPPPPPRNBQKBNR w KQkq -'

def candidate(move,rank,cp=None,mate=None,**kwargs):
    return dict(move=move,rank=rank,cp=cp,mate=mate,depth=8,**kwargs)

C=[candidate('e2e4',1,35),candidate('d2d4',2,30),candidate('g1f3',3,-20)]
class FakeTokenizer:
    def encode(self,s,add_special_tokens=False):
        import re
        tokens=re.findall(r'<[^>]+>|[a-h][1-8]|.',s)
        return [VOCAB[t] for t in tokens]
class TinyBody(nn.Module):
    def __init__(self):
        super().__init__(); self.emb=nn.Embedding(160,CONFIG['hidden_size']); self.linear=nn.Linear(CONFIG['hidden_size'],CONFIG['hidden_size'])
    def forward(self,input_ids,attention_mask,use_cache=False):
        h=self.emb(input_ids)*attention_mask[:,:,None]; return self.linear(h.cumsum(1)),None,None

def row(c=C):
    scores={v['move']:dict(v,depth=14,analysis='multipv') for v in c}; scores[c[0]['move']]['cp']=20; scores[c[1]['move']]['cp']=40
    return dict(fen=FEN,moves=[x['move'] for x in c],retrieval=c,best=c[1]['move'],target=c[1]['move'],covered=True,scores=scores,stratum={},contradictions=[],target_bound=False)

class ResidualTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): torch.set_num_threads(1)
    def test_zero_prior(self):
        m=r.SharedScorer(TinyBody()).eval(); p=r.rank_candidates(m,FakeTokenizer(),FEN,C,'cpu'); self.assertEqual(p['move'],'e2e4'); self.assertEqual(p['provider_rank'],1); self.assertEqual(list(p['delta'].values()),[0.,0.,0.])
    def test_permutation_and_padding(self):
        m=r.SharedScorer(TinyBody()).eval(); nn.init.normal_(m.head[-1].weight,std=.02)
        p=r.rank_candidates(m,FakeTokenizer(),FEN,C,'cpu'); q=r.rank_candidates(m,FakeTokenizer(),FEN,list(reversed(C)),'cpu')
        self.assertEqual(p['move'],q['move']); self.assertLess(max(abs(p['logits'][x]-q['logits'][x]) for x in p['p']),1e-5)
        a=r.prepare(FEN,C,FakeTokenizer()); b=r.prepare(FEN,[candidate('a7a8q',1,0)],FakeTokenizer()); z,d=r.score_batch(m,[a,b],'cpu'); self.assertLess(max(abs(z[0][i].item()-p['logits'][move]) for i,move in enumerate(a['moves'])),1e-5)
    def test_mate_and_bounds(self):
        self.assertGreater(r.score_value(candidate('e2e4',1,mate=8)),r.score_value(candidate('e2e4',1,cp=9999)))
        self.assertGreater(r.score_value(candidate('e2e4',1,mate=-9)),r.score_value(candidate('e2e4',1,mate=-2)))
        self.assertIsNone(r.score_value(candidate('e2e4',1,cp=1,upperbound=True)))
        m=r.SharedScorer(TinyBody()).eval(); p=r.rank_candidates(m,FakeTokenizer(),FEN,[candidate('e2e4',1),candidate('d2d4',2,100)],'cpu'); self.assertFalse(p['applied']); self.assertEqual(p['move'],'e2e4')
    def test_targets(self):
        x=row(); t,kind=target_distribution(x); self.assertEqual(kind,'soft_exact'); self.assertAlmostEqual(sum(t),1.); self.assertEqual(t.index(max(t)),1)
        del x['scores']['g1f3']; t,kind=target_distribution(x); self.assertEqual(kind,'hard_partial'); self.assertEqual(t,[0.,1.,0.])
        x['target_bound']=True; self.assertIsNone(target_distribution(x)[0])
    def test_gradient_and_learning(self):
        torch.manual_seed(42); m=r.SharedScorer(TinyBody()); e=r.prepare(FEN,C,FakeTokenizer()); e.update(target=[0.,1.,0.],kind='hard_partial',hard_target='d2d4',bypass=False)
        opt=torch.optim.AdamW(m.parameters(),lr=.003); sched=torch.optim.lr_scheduler.LambdaLR(opt,lambda _:1.)
        def loss(): return float(soft_loss(r.score_batch(m,[e],'cpu')[0][0],e).detach())
        initial=loss(); before=m.head[-1].weight.detach().clone(); a=SimpleNamespace(seed=42,batch=1,effective_batch=2,epoch=1)
        stats=train_epoch(m,[e]*8,'cpu',a,1,opt,sched)
        self.assertEqual(stats['updates'],4); self.assertGreater(stats['mean_grad_norm'],0); self.assertFalse(torch.equal(before,m.head[-1].weight)); self.assertLess(loss(),initial)
        p=r.rank_candidates(m,FakeTokenizer(),FEN,C,'cpu'); self.assertLessEqual(max(abs(v) for v in p['delta'].values()),r.MAX_DELTA+1e-6)
    def test_fixed_comparison_and_permutation(self):
        m=r.SharedScorer(TinyBody()).eval(); x=row(); p=r.rank_candidates(m,FakeTokenizer(),FEN,C,'cpu'); result,_=metrics([x],[p]); self.assertEqual(result['fixed_same_depth_cp']['n'],1); self.assertEqual(result['fixed_same_depth_cp']['neural'],20); self.assertEqual(result['fixed_same_depth_cp']['first'],20); self.assertTrue(permutation_check(m,[x],FakeTokenizer(),'cpu')['passed']); self.assertEqual(assessment(result,{'passed':True})['status'],'HOLD_100K')
    def test_prior_inconsistent_scores_and_rank(self):
        rows=[candidate('e2e4',1,-50),candidate('d2d4',2,100)]; z,_=r.prior_features(rows); self.assertGreater(z[0],z[1]); rz,_=r.prior_features(rows[::-1]); self.assertEqual(rz,z[::-1])
    @unittest.skipUnless(all(importlib.util.find_spec(x) for x in ('transformers','tokenizers')) and (Path(__file__).resolve().parents[2]/'src/model_minimind.py').exists(),'actual dependencies/backbone unavailable')
    def test_real_model(self):
        from RAG_policy import build_tokenizer
        tok=build_tokenizer(); m=r.model_factory().eval(); e=r.prepare(FEN,C,tok); z,d=r.score_batch(m,[e],'cpu'); self.assertEqual(z[0].numel(),3); self.assertTrue(torch.equal(d[0],torch.zeros_like(d[0])))
        self.assertTrue(permutation_check(m,[row()],tok,'cpu')['passed'])
        with tempfile.TemporaryDirectory() as t:
            path=Path(t)/'best.pt'; torch.save(dict(model_signature=r.signature(tok),model_state_dict=m.state_dict(),epoch=0),path); m2,_=r.load_checkpoint(path,tok); m2.eval(); self.assertEqual(r.rank_candidates(m2,tok,FEN,C,'cpu')['move'],'e2e4')

if __name__=='__main__': unittest.main()
