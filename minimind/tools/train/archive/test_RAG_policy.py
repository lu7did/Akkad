import sys, unittest, random
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from RAG_policy import VOCAB,IDS,context,masked_logits,CONFIG,build_tokenizer,prefix_ids
from RAG_trainer import score_key,teacher_target,batchify
FEN='rnbqkbnrpppppppp'+'.'*32+'PPPPPPPPRNBQKBNR w KQkq -'
class Test(unittest.TestCase):
    def test_vocab(self):
        self.assertEqual(len(VOCAB),160); self.assertEqual(VOCAB['<move>'],99); self.assertEqual(len(IDS),16)
    def test_context(self):
        self.assertEqual(context(FEN,['e2e4','d2d4']),FEN+'<rag><C1>e2e4<C2>d2d4</rag>')
        with self.assertRaises(ValueError): context(FEN,['e2e4','e2e4'])
    def test_teacher(self):
        t=dict(perspective='side_to_move',best_move='a',candidates=[dict(move='a',cp=50),dict(move='b',cp=40),dict(move='c',cp=10)])
        self.assertEqual(teacher_target(t,['c','a']),'a'); self.assertEqual(teacher_target(t,['c','b']),'b')
        self.assertEqual(teacher_target(t,['c','d'],[dict(move='d',cp=20)]),'d')
        self.assertGreater(score_key(dict(mate=2)),score_key(dict(cp=9000)))
        self.assertGreater(score_key(dict(mate=2)),score_key(dict(mate=3)))
        self.assertGreater(score_key(dict(mate=-5)),score_key(dict(mate=-2)))
    def test_mask(self):
        import torch
        from types import SimpleNamespace
        class Model(torch.nn.Module):
            def __init__(self): super().__init__(); self.z=torch.nn.Parameter(torch.randn(2,4,160))
            def forward(self,**kw): return SimpleNamespace(logits=self.z)
        m=Model(); x=torch.zeros((2,4),dtype=torch.long); z=masked_logits(m,x,x,torch.tensor([3,4]),torch.tensor([2,4])); self.assertTrue(torch.isneginf(z[0,2:]).all()); self.assertTrue(torch.isneginf(z[1,4:]).all()); loss=torch.nn.functional.cross_entropy(z,torch.tensor([1,3])); loss.backward(); self.assertTrue(torch.isfinite(m.z.grad).all())
    def test_hf(self):
        try: import tokenizers, transformers
        except ImportError: self.skipTest('HF libraries missing')
        tok=build_tokenizer(); self.assertEqual(len(tok),160)
        row=dict(fen=FEN,moves=['e2e4','d2d4'],target='e2e4'); x,mask,lengths,counts,y=batchify([row],tok,random.Random(1),'cpu'); self.assertEqual(int(counts[0]),2)
if __name__=='__main__': unittest.main()
