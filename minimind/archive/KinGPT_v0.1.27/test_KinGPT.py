"""Archived verification of production v0.1.27; no legacy module imports.
Run from any directory. Synthetic CPU model and simulated Stockfish responses.
"""
import contextlib, io, json, math, pickle, sys, tempfile, threading, time, unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch, Mock
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from KinGPT_backend import KinGPT, prompt, vocab, git_blob, PlainPickle
from KinGPT_augment import ordered, union, run_augment, Proposer
from KinGPT_worker import ProposalWorker
from KinGPT_play import Engine, parser, VERSION, Search, UCI, parse_go

def reference(model,fen,move):
    import torch
    p,s=model.ids(fen,move); total=0.
    with torch.inference_mode():
        for token in s:
            logits,_=model.model(torch.tensor([p],dtype=torch.long,device=model.device))
            total+=float(logits[0,-1].float().log_softmax(-1)[token].item()); p.append(token)
    return total
class Move:
    def __init__(self,m): self.m=m
    def uci(self): return self.m
class Legal(list):
    def count(self): return len(self)
class Board:
    def __init__(self): self.legal_moves=Legal(map(Move,['a2a3','a2a4','b2b3','b2b4'])); self.turn=True
    def fen(self,**kwargs): return '8/8/8/8/8/8/PP6/K6k w - - 0 1'

def rows(*moves): return [dict(move=m,rank=i+1,cp=10-i,depth=8) for i,m in enumerate(moves)]
class ProposerDouble:
    def __init__(self,fn): self.fn=fn; self.worker=ProposalWorker()
    def submit(self,board,allowed,deadline,stop): return self.worker.submit(lambda cancel:self.fn(board,allowed,deadline,cancel),deadline,stop)
    def close(self): return self.worker.close()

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
            self.assertAlmostEqual(actual[m],reference(model,f,m),places=5); self.assertAlmostEqual(actual[m],rev[m],places=5)
        self.assertTrue(all(v<0 for v in actual.values()))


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




class Orchestration(unittest.TestCase):
    def setUp(self):
        self.board=Board(); self.calls=[]; self.published=[]; self.workers=[]
    def tearDown(self):
        for w in self.workers: self.assertTrue(w.close())
    def proposer(self,fn=None):
        p=ProposerDouble(fn or (lambda *a:{'moves':['b2b3','a2a4']})); self.workers.append(p); return p
    def retrieve(self,d): return rows('a2a3','a2a4'),'stockfish'
    def verify(self,roots,ms): self.calls.append((roots,ms)); return rows(roots[-1])
    def run_arm(self,p=None,**kw):
        return run_augment(self.board,p or self.proposer(),self.retrieve,self.verify,publish=lambda rs,src:self.published.append((rs[0]['move'],src)),**kw)
    def test_union(self):
        self.assertEqual(union(['b','a'],['a','c','b']),['b','a','c']); self.assertEqual(ordered({'b':-1,'a':-1,'c':-2},2),['a','b'])
    def test_augment(self):
        r=self.run_arm(); self.assertEqual(self.calls[0][0],['a2a3','a2a4','b2b3']); self.assertEqual(r['move'],'b2b3'); self.assertTrue(r['verified']); self.assertEqual(self.published[0][0],'a2a3')
    def test_parallel(self):
        started=threading.Event(); release=threading.Event()
        def proposal(*args): started.set(); release.wait(1); return {'moves':['b2b3']}
        def retrieve(deadline): self.assertTrue(started.wait(.2)); release.set(); return rows('a2a3'),'stockfish'
        r=run_augment(self.board,self.proposer(proposal),retrieve,self.verify); self.assertTrue(r['verified']); self.assertEqual(r['move'],'b2b3')
    def test_error_degrades(self):
        def bad(*args): raise RuntimeError('device error')
        stop=threading.Event(); r=self.run_arm(self.proposer(bad),stop=stop)
        self.assertEqual(self.calls[0][0],['a2a3','a2a4']); self.assertEqual(r['move'],'a2a4'); self.assertEqual(r['source'],'sf_verify_verified'); self.assertTrue(r['llm_degraded']); self.assertFalse(stop.is_set())
    def test_timeout_degrades(self):
        release=threading.Event(); started=threading.Event()
        def proposal(*args): started.set(); release.wait(1); return {'moves':['b2b3']}
        def verify(roots,ms): self.assertTrue(started.is_set()); self.assertEqual(roots,['a2a3','a2a4']); release.set(); return rows('a2a4')
        try:
            r=run_augment(self.board,self.proposer(proposal),self.retrieve,verify,150,10,.4)
            self.assertTrue(r['verified']); self.assertTrue(r['llm_degraded']); self.assertEqual(r['llm'],[]); self.assertEqual(r['move'],'a2a4')
        finally: release.set()
    def test_invalid_verification(self):
        self.verify=lambda *args:rows('b2b4'); r=self.run_arm(); self.assertEqual(r['move'],'a2a3'); self.assertTrue(r['fallback'])
    def test_verification_timeout(self):
        def late(*args): time.sleep(.07); return rows('b2b3')
        self.verify=late; r=self.run_arm(budget_ms=60,reserve_ms=5); self.assertEqual(r['move'],'a2a3'); self.assertTrue(r['deadline_miss'])
    def test_provider_failure_legal(self):
        def bad(*args): raise TimeoutError('provider')
        self.retrieve=bad; r=self.run_arm(allowed=[Move('b2b4')]); self.assertEqual(r['move'],'b2b4'); self.assertTrue(r['emergency'])
    def test_provider_emergency(self):
        self.retrieve=lambda d:(rows('a2a3'),'legal_fallback'); r=self.run_arm(); self.assertEqual(r['move'],'a2a3'); self.assertTrue(r['fallback']); self.assertFalse(self.calls)
    def test_cancel(self):
        stop=threading.Event(); stop.set(); r=self.run_arm(stop=stop); self.assertIn(r['move'],[m.uci() for m in self.board.legal_moves]); self.assertFalse(self.calls)
    def test_restricted_roots(self):
        self.retrieve=lambda d:(rows('a2a3'),'stockfish'); r=self.run_arm(self.proposer(lambda *a:{'moves':['a2a3']}),allowed=[Move('a2a3')]); self.assertEqual(self.calls[0][0],['a2a3']); self.assertEqual(r['move'],'a2a3')
    def test_exact_proposer(self):
        model=SimpleNamespace(device='cpu',batch=2,scores=lambda f,ms:{m:-i for i,m in enumerate(ms)})
        p=Proposer(model,2)
        try:
            r=p.propose(self.board); self.assertEqual(r['moves'],['a2a3','b2b3']); self.assertEqual(r['method'],'exact'); self.assertEqual(r['sequences'],4)
        finally: self.assertTrue(p.close())

class Production(unittest.TestCase):
    def test_only_production_flags(self):
        p=parser()
        opts={o for a in p._actions for o in a.option_strings}
        for flag in ('--mode','--proposal-method','--alpha','--margin','--temperature','--beam-width','--sequential'):
            self.assertNotIn(flag,opts)
            with self.subTest(flag=flag),contextlib.redirect_stderr(io.StringIO()),self.assertRaises(SystemExit) as exc:
                p.parse_args([flag])
            self.assertEqual(exc.exception.code,2)
        a=p.parse_args(['--engine','stockfish.exe','--device','xpu','--timeout','250'])
        self.assertEqual((a.depth,a.k,a.llm_k,a.timeout),(8,5,5,250))
        self.assertEqual(VERSION,'0.1.27')

    def test_fixed_proposer(self):
        backend=SimpleNamespace(device='xpu'); a=parser().parse_args([])
        with patch('KinGPT_play.UCI.__init__',return_value=None),patch('KinGPT_play.Proposer') as proposer:
            engine=Engine(a,object(),backend,object())
            proposer.assert_called_once_with(backend,5)
            self.assertIs(engine.proposer,proposer.return_value)

    def make_job(self,data=None,fallback=True):
        return SimpleNamespace(board=object(),fallback=[1] if fallback else [],data=data or {},lock=threading.Lock(),done=False,result=None,work_complete=False,deadline=1000.,budget=250,stop=threading.Event(),roots=None,k=5,depth=8)

    def test_augment_is_only_normal_path(self):
        e=Engine.__new__(Engine); e.a=parser().parse_args([]); e.proposer=object(); e.chain=SimpleNamespace(); e.verifier=SimpleNamespace()
        job=self.make_job(); rows=[{'move':'e2e4','rank':1}]
        def run(*args):
            self.assertIs(args[1],e.proposer)
            args[9](rows,'augment_verified')
            return dict(reason='verified',roots=['e2e4'],source='augment_verified')
        with patch('KinGPT_play.run_augment',side_effect=run) as rm,patch.object(e,'finish') as finish,patch.object(e,'send'),patch('KinGPT_play.log'):
            e.run_search(job)
            rm.assert_called_once(); finish.assert_called_once_with(job)
        self.assertEqual(job.result,([(rows[0],None)],'augment_verified')); self.assertTrue(job.work_complete)

    def test_explicit_nodes_mate_limit_preserved(self):
        e=Engine.__new__(Engine); e.a=parser().parse_args([])
        rows=[{'move':'e2e4','rank':1}]
        for limits in ({'nodes':1000},{'mate':3}):
            job=self.make_job(limits)
            with patch('KinGPT_play.run_augment') as rm,patch.object(e,'finish'),patch('KinGPT_play.log'),patch('KinGPT_play.time.monotonic',return_value=0):
                from unittest.mock import Mock
                e.chain=Mock(); e.chain.retrieve.return_value={'candidates':rows,'source':'stockfish'}
                e.run_search(job); rm.assert_not_called()
                self.assertEqual(e.chain.retrieve.call_args.args[-2:],(limits.get('nodes'),limits.get('mate')))
                self.assertEqual(job.result,([(rows[0],None)],'stockfish_provider_first'))

    def test_terminal(self):
        e=Engine.__new__(Engine); job=self.make_job(fallback=False)
        with patch('KinGPT_play.run_augment') as rm,patch.object(e,'finish'):
            e.run_search(job); rm.assert_not_called()
        self.assertEqual(job.result,([], 'terminal'))


    def test_watchdog_and_late_output(self):
        e=Engine.__new__(Engine); e.closing=False; e.output_lock=threading.Lock()
        j=self.make_job(); j.start=time.monotonic(); j.hold=False; j.timer=None; j.multipv=1; j.fallback=[({'move':'a2a3','rank':1},None)]
        with patch.object(e,'send') as send,patch('KinGPT_play.log'):
            e.finish(j,True); e.finish(j,True)
        self.assertEqual([x.args[0] for x in send.call_args_list if x.args[0].startswith('bestmove')],['bestmove a2a3']); self.assertTrue(j.stop.is_set())
    def test_empty_explicit_limit_keeps_legal_fallback(self):
        e=Engine.__new__(Engine); e.a=parser().parse_args([]); j=self.make_job({'nodes':1}); j.fallback=[({'move':'a2a3'},None)]
        e.chain=Mock(); e.chain.retrieve.return_value={'candidates':[],'source':'stockfish'}
        with patch.object(e,'finish'),patch('KinGPT_play.log'):
            e.run_search(j)
        self.assertIsNone(j.result); self.assertTrue(j.work_complete)
    def test_no_old_imports(self):
        for name in ('RAG_play','RAG_policy','RAG_residual','KinGPT_kv','KinGPT_policy','KinGPT_bench','RAG_trainer'):
            self.assertNotIn(name,sys.modules)

class Setup(unittest.TestCase):
    def test_existing_manifest_no_download_or_sample_dependency(self):
        sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'tools/train'))
        try:
            import KinGPT_setup as setup
            with tempfile.TemporaryDirectory() as d:
                assets=Path(d); (assets/setup.WEIGHTS).write_bytes(b'weight'); (assets/'meta.pkl').write_bytes(b'vocab')
                (assets/'manifest.json').write_text(json.dumps({'model_blob':setup.MODEL_BLOB,'files':{n:{'sha256':setup.sha256(assets/n)} for n in (setup.WEIGHTS,'meta.pkl')}}))
                with patch.object(setup,'fetch_blob') as fetch,patch.object(setup,'git_blob',return_value=setup.META_BLOB),patch.object(setup,'vocab'),patch.object(setup,'get_json',side_effect=AssertionError('network')),contextlib.redirect_stdout(io.StringIO()):
                    setup.setup(assets)
                self.assertEqual([call.args[0].name for call in fetch.call_args_list],['model.py','LICENSE'])
        finally: sys.path.pop(0)

if __name__=='__main__': unittest.main(verbosity=2)
