"""Deterministic v24 contracts, no downloads / real engine / accelerator needed."""
import sys, threading, time, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from KinGPT_worker import ProposalWorker
from KinGPT_kv import cached_scores, forward_cached
from KinGPT_augment import run_mode, Proposer, ordered
from KinGPT_backend import KinGPT, prompt
from test_KinGPT_augment import Board, Move, rows


class Worker(unittest.TestCase):
    def test_persistent_thread(self):
        w=ProposalWorker()
        try:
            ids=[w.submit(lambda cancel:threading.get_ident()).wait() for _ in range(5)]
            self.assertEqual(len(set(ids)),1); self.assertNotEqual(ids[0],threading.get_ident())
        finally: self.assertTrue(w.close())
    def test_timeout_busy_recovery(self):
        w=ProposalWorker(); entered=threading.Event(); release=threading.Event()
        def slow(stop): entered.set(); release.wait(2); return 'STALE'
        try:
            t=w.submit(slow,time.monotonic()+.05); self.assertTrue(entered.wait(1))
            with self.assertRaises(TimeoutError): t.wait()
            with self.assertRaises(TimeoutError): w.submit(lambda stop:'WRONG')
            release.set(); self.assertTrue(t.done.wait(1)); self.assertTrue(t.stop.is_set())
            with self.assertRaises(TimeoutError): t.wait()
            self.assertEqual(w.submit(lambda stop:'NEW').wait(),'NEW')
        finally: release.set(); w.close()
    def test_external_stop_does_not_poison_next_job(self):
        w=ProposalWorker(); stop=threading.Event(); stop.set()
        try:
            t=w.submit(lambda cancel:'wrong',stop=stop)
            with self.assertRaises(TimeoutError): t.wait()
            self.assertTrue(t.done.wait(1))
            self.assertEqual(w.submit(lambda cancel:'ok').wait(),'ok')
        finally: w.close()


class Fallback(unittest.TestCase):
    def setUp(self): self.b=Board(); self.calls=[]
    def retrieve(self,d): return rows('a2a3','a2a4'),'stockfish'
    def verify(self,roots,ms): self.calls.append((roots,ms)); return rows(roots[-1] if roots else 'a2a4')
    def test_error_degrades_to_sf_verify(self):
        class P:
            def propose(self,*args): raise RuntimeError('device error')
        stop=threading.Event()
        r=run_mode(self.b,'augment',P(),self.retrieve,self.verify,250,15,.4,stop=stop,drain=True)
        self.assertEqual(self.calls[0][0],['a2a3','a2a4']); self.assertGreater(self.calls[0][1],0)
        self.assertEqual(r['move'],'a2a4'); self.assertEqual(r['source'],'sf_verify_verified')
        self.assertTrue(r['llm_degraded']); self.assertTrue(r['verified']); self.assertFalse(stop.is_set())
    def test_timed_out_proposal_still_verifies(self):
        release=threading.Event(); started=threading.Event(); w=ProposalWorker()
        class P:
            def submit(self,board,allowed,deadline,stop):
                def late(cancel): started.set(); release.wait(1); return {'moves':['b2b3']}
                return w.submit(late,deadline,stop)
        try:
            def verify(roots,ms):
                self.assertTrue(started.is_set()); self.assertEqual(roots,['a2a3','a2a4']); release.set(); return rows('a2a4')
            r=run_mode(self.b,'augment',P(),self.retrieve,verify,150,10,.4,drain=True)
            self.assertEqual(r['move'],'a2a4'); self.assertTrue(r['verified']); self.assertTrue(r['llm_degraded']); self.assertEqual(r['llm'],[])
        finally: release.set(); w.close()
    def test_every_nonterminal_mode_legal_on_failure(self):
        class P:
            def propose(self,*args): raise TimeoutError('test')
        def bad(*args): raise TimeoutError('test')
        for mode in ('retriever','kingpt','sf_verify','llm_verify','augment','direct'):
            with self.subTest(mode=mode):
                r=run_mode(self.b,mode,P(),bad,bad,100,5,.4,allowed=[Move('b2b4')],drain=True)
                self.assertEqual(r['move'],'b2b4'); self.assertTrue(r['emergency']); self.assertTrue(r['fallback']); self.assertFalse(r['verified'])
    def test_verification_failure_keeps_provider(self):
        class P:
            def propose(self,*args): raise TimeoutError('test')
        def bad(*args): raise RuntimeError('test')
        r=run_mode(self.b,'augment',P(),self.retrieve,bad,250,15,.4,drain=True)
        self.assertEqual(r['move'],'a2a3'); self.assertTrue(r['fallback']); self.assertFalse(r['verified'])
    def test_stop_does_not_verify(self):
        class P:
            def propose(self,*args): return {'moves':['b2b3']}
        stop=threading.Event(); stop.set()
        r=run_mode(self.b,'augment',P(),self.retrieve,self.verify,100,5,.4,stop=stop,drain=True)
        self.assertIn(r['move'],[m.uci() for m in self.b.legal_moves]); self.assertFalse(self.calls)


class KV(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import torch
        torch.set_num_threads(1)
    def model(self,chars):
        import torch
        from torch import nn
        from torch.nn import functional as F
        from types import SimpleNamespace
        # A real causal attention Transformer with the upstream nanoGPT module
        # layout, deterministic random weights. Not the downloaded 25M model.
        class Attn(nn.Module):
            def __init__(self):
                super().__init__(); self.n_embd=32; self.n_head=4; self.c_attn=nn.Linear(32,96,bias=False); self.c_proj=nn.Linear(32,32,bias=False); self.resid_dropout=nn.Dropout(.05)
            def forward(self,x):
                b,t,c=x.shape; q,k,v=self.c_attn(x).split(c,dim=2)
                q,k,v=[z.view(b,t,4,8).transpose(1,2) for z in (q,k,v)]
                z=F.scaled_dot_product_attention(q,k,v,is_causal=True,dropout_p=0.)
                return self.resid_dropout(self.c_proj(z.transpose(1,2).contiguous().view(b,t,c)))
        class Block(nn.Module):
            def __init__(self):
                super().__init__(); self.ln_1=nn.LayerNorm(32,bias=False); self.attn=Attn(); self.ln_2=nn.LayerNorm(32,bias=False); self.mlp=nn.Sequential(nn.Linear(32,128,bias=False),nn.GELU(),nn.Linear(128,32,bias=False),nn.Dropout(.05))
            def forward(self,x):
                x=x+self.attn(self.ln_1(x)); return x+self.mlp(self.ln_2(x))
        class GPT(nn.Module):
            def __init__(self):
                super().__init__(); self.config=SimpleNamespace(block_size=128); self.transformer=nn.ModuleDict(dict(wte=nn.Embedding(len(chars),32),wpe=nn.Embedding(128,32),drop=nn.Dropout(.05),h=nn.ModuleList([Block(),Block()]),ln_f=nn.LayerNorm(32,bias=False))); self.lm_head=nn.Linear(32,len(chars),bias=False); self.transformer.wte.weight=self.lm_head.weight
            def forward(self,idx,targets=None):
                tr=self.transformer; x=tr.drop(tr.wte(idx)+tr.wpe(torch.arange(idx.size(1),device=idx.device)))
                for b in tr.h: x=b(x)
                z=self.lm_head(tr.ln_f(x)); return (z if targets is not None else z[:,-1:]),None
        torch.manual_seed(123); m=KinGPT.__new__(KinGPT); m.stoi={c:i for i,c in enumerate(chars)}; m.itos={i:c for c,i in m.stoi.items()}; m.batch=3; m.device='cpu'; m.model=GPT().eval(); return m
    def test_all_logp_and_permutation(self):
        fen='7k/P7/8/8/8/8/8/7K w - - 0 1'; moves=['a7a8q','a7a8n','a7a8r','a7a8b','h1g1','h1g2','h1h2']
        m=self.model(sorted(set(prompt(fen)+''.join(moves)+'\n')))
        exact=m.scores(fen,moves); cached=cached_scores(m,fen,moves); reverse=cached_scores(m,fen,moves[::-1])
        self.assertEqual(set(exact),set(cached)); self.assertEqual(ordered(exact,5),ordered(cached,5))
        for a in moves:
            self.assertAlmostEqual(exact[a],cached[a],places=4); self.assertAlmostEqual(cached[a],reverse[a],places=4); self.assertAlmostEqual(cached[a],m.reference_score(fen,a),places=4)
    def test_offset_mask_and_positions(self):
        import torch
        m=self.model(list('0123456789')); x=torch.tensor([[1,2,3,4,5,6,7]]); p=x[:,:3]; suffix=x[:,3:]
        with torch.inference_mode():
            all_z,_=m.model(x,targets=x); _,past=forward_cached(m.model,p); z,_=forward_cached(m.model,suffix,past)
        torch.testing.assert_close(all_z[:,3:],z,atol=1e-5,rtol=1e-5)
    def test_cancel_before_prefill(self):
        f='7k/P7/8/8/8/8/8/7K w - - 0 1'; m=self.model(sorted(set(prompt(f)+'a7a8q\n'))); stop=threading.Event(); stop.set()
        with self.assertRaises(TimeoutError): cached_scores(m,f,['a7a8q'],stop=stop)

if __name__=='__main__': unittest.main(verbosity=2)
