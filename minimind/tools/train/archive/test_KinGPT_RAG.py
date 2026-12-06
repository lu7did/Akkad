import math,sys,tempfile,unittest,pickle,random
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from KinGPT_backend import KinGPT,prompt,vocab,git_blob,PlainPickle
from KinGPT_policy import choose,distribution

class Policies(unittest.TestCase):
    def setUp(self):
        self.rows=[dict(move='a',cp=40,mate=None),dict(move='b',cp=32,mate=None),dict(move='c',cp=-450,mate=None)]; self.ll={'a':-2.,'b':-1.,'c':-.1}
    def test_endpoints(self):
        self.assertEqual(choose(self.rows,self.ll,'fusion',0)['move'],'a'); self.assertEqual(choose(self.rows,self.ll,'fusion',1)['move'],'c'); self.assertEqual(choose(self.rows,self.ll,'selector')['move'],'c')
    def test_fusion(self):
        r=choose(self.rows,self.ll,'fusion',.5); self.assertEqual(r['move'],'b'); self.assertAlmostEqual(sum(r['final'].values()),1)
    def test_verifier(self):
        self.assertEqual(choose(self.rows,self.ll,'verifier',margin=50)['move'],'b'); self.assertEqual(choose(self.rows,self.ll,'verifier',margin=5)['move'],'a')
    def test_missing(self):
        self.rows[1]['cp']=None; self.assertEqual(choose(self.rows,self.ll,'fusion')['reason'],'missing_or_bounded_provider_score')
        self.rows[1]['cp']=32; self.rows[1]['lowerbound']=True; self.assertEqual(choose(self.rows,self.ll,'verifier')['move'],'a')
    def test_mates(self):
        rows=[dict(move='a',mate=2),dict(move='b',mate=4),dict(move='c',cp=900)]; self.assertEqual(choose(rows,self.ll,'fusion')['move'],'a')
        rows=[dict(move='a',mate=-2),dict(move='b',mate=-4),dict(move='c',mate=-3)]; self.assertEqual(choose(rows,self.ll,'verifier')['move'],'b')
        rows[0]=dict(move='a',cp=-500); self.assertEqual(choose(rows,self.ll,'fusion')['move'],'a')
    def test_stability(self):
        self.assertAlmostEqual(sum(distribution({'a':-10000,'b':-10001}).values()),1); self.assertRaises(ValueError,distribution,{'a':float('nan')})

class Backend(unittest.TestCase):
    def test_prompt(self):
        f='8/8/8/8/8/8/8/K6k w - - 0 1'; self.assertEqual(prompt(f),'<|position-start|>\nFEN: '+f+'\nBest move (UCI): '); self.assertRaises(ValueError,prompt,'bad')
    def test_pickle_restrict(self):
        import io
        with self.assertRaises(pickle.UnpicklingError): PlainPickle(io.BytesIO(pickle.dumps(Path))).load()
    def test_vocab(self):
        chars=[chr(x) for x in range(32,90)]; stoi={c:i for i,c in enumerate(chars)}; itos={i:c for c,i in stoi.items()}
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'meta.pkl'; p.write_bytes(pickle.dumps({'stoi':stoi,'itos':itos})); self.assertEqual(vocab(p),(stoi,itos))
    def test_scores_real_torch(self):
        import torch
        from types import SimpleNamespace
        # Synthetic causal model exercises the upstream API contract; NOT the pretrained model.
        class Toy(torch.nn.Module):
            def __init__(self,n): super().__init__(); self.config=SimpleNamespace(block_size=256); self.emb=torch.nn.Embedding(n,16); self.out=torch.nn.Linear(16,n)
            def forward(self,x,targets=None):
                z=self.out(self.emb(x).cumsum(1)*.02); return (z if targets is not None else z[:,-1:,:],None)
        f='7k/P7/8/8/8/8/8/7K w - - 0 1'; chars=sorted(set(prompt(f)+'a7a8q\na7a8n\nh1g1')); model=KinGPT.__new__(KinGPT); model.stoi={c:i for i,c in enumerate(chars)}; model.itos={i:c for c,i in model.stoi.items()}; model.batch=2; model.device='cpu'; torch.manual_seed(42); model.model=Toy(len(chars)).eval()
        moves=['a7a8q','a7a8n','h1g1']; actual=model.scores(f,moves); rev=model.scores(f,moves[::-1]);
        for m in moves:
            self.assertAlmostEqual(actual[m],model.reference_score(f,m),places=5); self.assertAlmostEqual(actual[m],rev[m],places=5)
        self.assertTrue(all(v<0 for v in actual.values()))

class Bench(unittest.TestCase):
    def test_summary_and_selection(self):
        from KinGPT_bench import POLICIES,summarize,select
        r={'expected':['b'],'moves':['a','b'],'fixed_cp':True,'picks':{n:('a' if n=='retriever' else 'b') for n in POLICIES},'cp':{n:{'cp_loss':20 if n=='retriever' else 0,'mate_outcome':None} for n in POLICIES}}
        s=summarize([r]*4); self.assertEqual(s['selector']['rescued'],4); self.assertEqual(s['selector']['fixed_cp_delta'],-20); self.assertNotEqual(select(s),'retriever')
        for name in POLICIES: r['picks'][name]='a'; r['cp'][name]['cp_loss']=20
        self.assertEqual(select(summarize([r]*4)),'retriever')
    def test_journal(self):
        from KinGPT_bench import score_cache
        # No chess import required for cache test; patch legal() only.
        from unittest.mock import patch
        class M:
            signature={'test':1}; device='cpu'; calls=0
            def scores(self,fen,ms): self.calls+=1; return {m:-float(i+1) for i,m in enumerate(ms)}
        model=M(); records=[dict(fen6='fen',moves=['a'],board=None)]
        with tempfile.TemporaryDirectory() as d,patch('KinGPT_bench.legal',return_value=['a','b']):
            p=Path(d)/'scores.jsonl'; first=score_cache(model,records,p); 
            with p.open('ab') as f: f.write(b'{partial')
            again=score_cache(model,records,p); self.assertEqual(first,again); self.assertEqual(model.calls,1)
if __name__=='__main__': unittest.main()
