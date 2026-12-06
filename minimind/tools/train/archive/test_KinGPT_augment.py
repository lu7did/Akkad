import json, math, sys, threading, time, unittest, tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from KinGPT_augment import ordered, union, beam_scores, run_mode, Proposer
from KinGPT_backend import KinGPT, prompt

class Move:
    def __init__(self,m): self.m=m
    def uci(self): return self.m
class Board:
    def __init__(self): self.legal_moves=list(map(Move,['a2a3','a2a4','b2b3','b2b4']))
    def fen(self,**kwargs): return '8/8/8/8/8/8/PP6/K6k w - - 0 1'
class FakeProposer:
    def propose(self,board,allowed,deadline,stop):
        return {'moves':['b2b3','a2a4'],'logp':{'b2b3':-1,'a2a4':-2},'method':'exact'}

def rows(*moves): return [dict(move=m,rank=i+1,cp=10-i,depth=8) for i,m in enumerate(moves)]
class Orchestration(unittest.TestCase):
    def setUp(self): self.board=Board(); self.p=FakeProposer(); self.verify_roots=[]; self.published=[]
    def retrieve(self,deadline): return rows('a2a3','a2a4'),'stockfish'
    def verify(self,roots,ms): self.verify_roots.append((roots,ms)); return rows(roots[-1] if roots else 'b2b4')
    def run_arm(self,mode,**kw): return run_mode(self.board,mode,self.p,self.retrieve,self.verify,250,15,.4,publish=lambda rs,src:self.published.append((rs[0]['move'],src)),drain=True,**kw)
    def test_union(self): self.assertEqual(union(['b','a'],['a','c','b']),['b','a','c']); self.assertEqual(ordered({'b':-1,'a':-1,'c':-2},2),['a','b'])
    def test_augment(self):
        r=self.run_arm('augment'); self.assertEqual(self.verify_roots[0][0],['a2a3','a2a4','b2b3']); self.assertEqual(r['move'],'b2b3'); self.assertEqual(r['reason'],'verified'); self.assertEqual(self.published[0][0],'a2a3')
    def test_controls(self):
        for mode,expected in [('sf_verify',['a2a3','a2a4']),('llm_verify',['b2b3','a2a4']),('direct',None)]:
            self.verify_roots=[]; r=self.run_arm(mode); self.assertEqual(self.verify_roots[0][0],expected); self.assertEqual(r['reason'],'verified')
        self.verify_roots=[]; self.assertEqual(self.run_arm('retriever')['move'],'a2a3'); self.assertEqual(self.run_arm('kingpt')['move'],'b2b3'); self.assertFalse(self.verify_roots)
    def test_fallback_bad_root(self):
        self.verify=lambda roots,ms:rows('b2b4'); r=self.run_arm('augment'); self.assertEqual(r['move'],'a2a3'); self.assertTrue(r['fallback']); self.assertEqual(r['reason'],'verification_failed')
    def test_fallback_no_provider(self):
        self.retrieve=lambda deadline:(rows('a2a3'),'legal_fallback'); r=self.run_arm('augment'); self.assertEqual(r['move'],'a2a3'); self.assertTrue(r['fallback']); self.assertFalse(self.verify_roots)
    def test_cancel(self):
        stop=threading.Event(); stop.set(); r=self.run_arm('augment',stop=stop); self.assertTrue(r['fallback']); self.assertFalse(self.verify_roots)
    def test_parallel_overlap(self):
        started=threading.Event(); release=threading.Event()
        class P(FakeProposer):
            def propose(self,*args): started.set(); release.wait(.1); return super().propose(*args)
        def retrieve(deadline): self.assertTrue(started.wait(.1)); release.set(); return self.retrieve(deadline)
        r=run_mode(self.board,'augment',P(),retrieve,self.verify,250,15,.4,drain=True); self.assertEqual(r['reason'],'verified')
    def test_restricted_roots(self):
        self.retrieve=lambda deadline:(rows('a2a3'),'stockfish'); self.p=type('P',(),{'propose':lambda *args:{'moves':['a2a3'],'logp':{'a2a3':-1}}})()
        r=self.run_arm('augment',allowed=[Move('a2a3')]); self.assertEqual(r['move'],'a2a3'); self.assertEqual(self.verify_roots[0][0],['a2a3'])
    def test_timeout_keeps_first(self):
        def late(roots,ms): time.sleep(.06); return rows('b2b3')
        r=run_mode(self.board,'augment',self.p,self.retrieve,late,50,5,.4,drain=True); self.assertTrue(r['deadline_miss']); self.assertEqual(r['move'],'a2a3')

class Beam(unittest.TestCase):
    def test_real_torch_exact_and_promotions(self):
        import torch
        from types import SimpleNamespace
        class Toy(torch.nn.Module):
            def __init__(self,n): super().__init__(); self.config=SimpleNamespace(block_size=256); self.emb=torch.nn.Embedding(n,12); self.out=torch.nn.Linear(12,n)
            def forward(self,x,targets=None):
                z=self.out(self.emb(x).cumsum(1)*.01); return z if targets is not None else z[:,-1:,:],None
        fen='7k/P7/8/8/8/8/8/7K w - - 0 1'; moves=['a7a8q','a7a8n','a7a8r','a7a8b','h1g1','h1g2','h1h2']; chars=sorted(set(prompt(fen)+''.join(moves)+'\n')); model=KinGPT.__new__(KinGPT); model.stoi={c:i for i,c in enumerate(chars)}; model.itos={i:c for c,i in model.stoi.items()}; model.batch=3; model.device='cpu'; torch.manual_seed(42); model.model=Toy(len(chars)).eval()
        exact=model.scores(fen,moves); beam,stats=beam_scores(model,fen,moves,5,16); self.assertEqual(list(beam),ordered(exact,5))
        for m in beam: self.assertAlmostEqual(beam[m],exact[m],places=5)
        rev,_=beam_scores(model,fen,moves[::-1],5,16); self.assertEqual(rev,beam); self.assertGreater(stats['completed'],0)
        stop=threading.Event(); stop.set(); self.assertRaises(TimeoutError,beam_scores,model,fen,moves,5,16,None,stop)

class Benchmark(unittest.TestCase):
    def test_coverage_and_summary(self):
        from KinGPT_augment_bench import coverage,summarize_live,MODES
        c=coverage([dict(fen6='fen',moves=['a','b'],logp={'a':-2,'b':-3,'c':-1},expected=['c'])],2); self.assertEqual(c['additional_hits'],1); self.assertEqual(c['mean_extra'],1)
        def item(hit): return dict(move='a',hit=hit,legal=True,reason='verified',rows=[dict(depth=8)],roots=['a'],sf=[],llm=[],teacher_same_depth=True,teacher_comparison=dict(cp_loss=0 if hit else 25,mate_outcome=None),wall_ms=100,retrieve_ms=10,llm_ms=20,verify_ms=70)
        r=dict(expected=['a'],outcomes={m:item(m=='augment') for m in MODES}); s=summarize_live([r]*3); self.assertEqual(s['augment']['sf_rescued'],3); self.assertEqual(s['augment']['paired_cp']['direct']['delta'],-25); self.assertEqual(s['augment']['common_cp_n'],3)
    def test_live_journal_resume(self):
        from unittest.mock import patch
        from types import SimpleNamespace
        from KinGPT_augment_bench import run_live,MODES
        class SF:
            calls=0
            def __init__(self,*args): pass
            def __enter__(self): return self
            def __exit__(self,*args): pass
            def warm(self,*args): pass
            def search(self,board,roots,k,ms,depth=None):
                SF.calls+=1; return rows(*(roots or ['a2a3','a2a4'])[:k])
        class P(FakeProposer):
            def propose(self,board,allowed=None,deadline=None,stop=None): return super().propose(board,allowed,deadline,stop)
        b=Board(); rec=dict(board=b,fen6=b.fen(),expected=['b2b3'],synthetic=True)
        a=SimpleNamespace(engine='mock',threads=1,hash_mb=16,k=2,depth=8,budget=250,reserve_ms=15,retrieve_fraction=.4)
        with tempfile.TemporaryDirectory() as d,patch.dict(sys.modules,{'chess':SimpleNamespace(Board=Board)}),patch('KinGPT_augment_bench.LocalSearch',SF):
            j=Path(d)/'live.jsonl'; identity={'a':1}; first=run_live([rec],P(),a,'test',j,identity); calls=SF.calls
            with j.open('ab') as f: f.write(b'{partial')
            second=run_live([rec],P(),a,'test',j,identity); self.assertEqual(first,second); self.assertEqual(calls,SF.calls); self.assertEqual(set(second[0]['outcomes']),set(MODES))
if __name__=='__main__': unittest.main()
