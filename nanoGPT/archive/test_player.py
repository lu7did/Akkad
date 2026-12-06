"""Archived verification of production v0.1.31; no legacy module imports.
Run from any directory. Synthetic CPU model and simulated Stockfish responses.
"""
import contextlib, io, json, math, pickle, sys, tempfile, threading, time, unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch, Mock
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from backend import NanoGPT, prompt, vocab, git_blob, PlainPickle
from augment import ordered, run_guided_search, Proposer, LocalSearch, parse_k, resolve_k
from worker import ProposalWorker
from player import Engine, parser, VERSION, Search, UCI, parse_go

def reference(model,fen,move):
    import torch
    p,s=model.ids(fen,move); total=0.
    with torch.inference_mode():
        for token in s:
            logits,_=model.model(torch.tensor([p],dtype=torch.long,device=model.device))
            total+=float(logits[0,-1].float().log_softmax(-1)[token].item()); p.append(token)
    return total
class Move:
    def __init__(self,m): self.m=m; self.promotion=None
    def uci(self): return self.m
class Legal(list):
    def count(self): return len(self)
class Board:
    def __init__(self): self.legal_moves=Legal(map(Move,['a2a3','a2a4','b2b3','b2b4'])); self.turn=True
    def fen(self,**kwargs): return '8/8/8/8/8/8/PP6/K6k w - - 0 1'
    def copy(self): return self
    def is_capture(self,m): return False

def rows(*moves): return [dict(move=m,rank=i+1,cp=10-i,depth=8) for i,m in enumerate(moves)]
class ProposerDouble:
    def __init__(self,fn): self.fn=fn; self.worker=ProposalWorker()
    def submit(self,board,allowed,deadline,stop,*,k=None): return self.worker.submit(lambda cancel:self.fn(board,allowed,deadline,cancel,k),deadline,stop)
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
        f='7k/P7/8/8/8/8/8/7K w - - 0 1'; chars=sorted(set(prompt(f)+'a7a8q\na7a8n\nh1g1')); model=NanoGPT.__new__(NanoGPT); model.stoi={c:i for i,c in enumerate(chars)}; model.itos={i:c for c,i in model.stoi.items()}; model.batch=2; model.device='cpu'; torch.manual_seed(42); model.model=Toy(len(chars)).eval()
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




class Guided(unittest.TestCase):
    def setUp(self):
        self.board=Board(); self.calls=[]; self.published=[]; self.workers=[]
    def tearDown(self):
        for w in self.workers: self.assertTrue(w.close())
    def proposer(self,fn=None):
        p=ProposerDouble(fn or (lambda board,allowed,deadline,stop,k:{'moves': [m for m in ['b2b3','a2a4','a2a3','b2b4'] if allowed is None or m in [x.uci() for x in allowed]][:k]})); self.workers.append(p); return p
    def verify(self,roots,ms): self.calls.append((roots,ms)); return rows(roots[-1])
    def run_arm(self,p=None,**kw):
        return run_guided_search(self.board,p or self.proposer(),self.verify,publish=lambda rs,src:self.published.append((rs[0]['move'],src)),**kw)
    def test_top_k_only(self):
        r=self.run_arm(k=2); self.assertEqual(self.calls[0][0],['b2b3','a2a4']); self.assertEqual(len(self.calls),1); self.assertEqual(r['move'],'a2a4'); self.assertTrue(r['verified']); self.assertEqual(self.published[0],('b2b3','neural_fallback'))
    def test_k_per_job_and_fewer_legal_moves(self):
        p=self.proposer(); r=self.run_arm(p,k=1); self.assertEqual(r['roots'],['b2b3']); r=self.run_arm(p,k=10); self.assertEqual(len(r['roots']),4); self.assertEqual(len(self.calls),2)
    def test_illegal_proposal_rejected(self):
        r=self.run_arm(self.proposer(lambda *a:{'moves':['h9h4','a2a4']}),k=2); self.assertFalse(self.calls); self.assertEqual(r['source'],'legal_fallback'); self.assertTrue(r['fallback'])
    def test_incomplete_proposal_rejected(self):
        r=self.run_arm(self.proposer(lambda *a:{'moves':['b2b3']}),k=2); self.assertFalse(self.calls); self.assertEqual(r['source'],'legal_fallback')
    def test_duplicate_proposal_rejected(self):
        r=self.run_arm(self.proposer(lambda *a:{'moves':['b2b3','b2b3']}),k=2); self.assertFalse(self.calls); self.assertEqual(r['source'],'legal_fallback')
    def test_neural_error_no_stockfish(self):
        def bad(*args): raise RuntimeError('device error')
        r=self.run_arm(self.proposer(bad)); self.assertFalse(self.calls); self.assertEqual(r['source'],'legal_fallback'); self.assertIsNone(r['rows'][0]['cp'])
    def test_neural_timeout_no_stockfish(self):
        release=threading.Event()
        def slow(*a): release.wait(1); return {'moves':['b2b3']}
        try:
            r=self.run_arm(self.proposer(slow),k=1,budget_ms=60,reserve_ms=5); self.assertFalse(self.calls); self.assertEqual(r['source'],'legal_fallback')
        finally: release.set()
    def test_invalid_verification_falls_back_top_one(self):
        self.verify=lambda *args:rows('b2b4'); r=self.run_arm(k=2); self.assertEqual(r['move'],'b2b3'); self.assertEqual(r['source'],'neural_fallback'); self.assertIsNone(r['rows'][0]['cp'])
    def test_verification_timeout(self):
        def late(*args): time.sleep(.08); return rows('a2a4')
        self.verify=late; r=self.run_arm(k=2,budget_ms=60,reserve_ms=5); self.assertEqual(r['move'],'b2b3'); self.assertTrue(r['deadline_miss']); self.assertFalse(r['verified'])
    def test_cancel(self):
        stop=threading.Event(); stop.set(); r=self.run_arm(stop=stop); self.assertFalse(self.calls); self.assertEqual(r['source'],'legal_fallback')
    def test_restricted_roots(self):
        r=self.run_arm(k=10,allowed=[Move('a2a3')]); self.assertEqual(self.calls[0][0],['a2a3']); self.assertEqual(r['move'],'a2a3')
    def test_terminal(self):
        r=self.run_arm(k=2,allowed=[]); self.assertEqual(r['source'],'terminal'); self.assertIsNone(r['move']); self.assertFalse(self.calls)
    def test_exact_proposer(self):
        model=SimpleNamespace(device='cpu',batch=2,scores=lambda f,ms:{m:-i for i,m in enumerate(ms)})
        p=Proposer(model,2)
        try:
            r=p.propose(self.board,k=3); self.assertEqual(r['moves'],['a2a3','b2b3','a2a4']); self.assertEqual(r['method'],'exact'); self.assertEqual(r['sequences'],4); self.assertEqual(len(p.propose(self.board,k=1)['moves']),1)
        finally: self.assertTrue(p.close())
    def test_incomplete_scores(self):
        model=SimpleNamespace(device='cpu',batch=2,scores=lambda f,ms:{})
        p=Proposer(model,2)
        try:
            with self.assertRaises(ValueError): p.propose(self.board)
        finally: p.close()

class Production(unittest.TestCase):
    def test_cli_help_and_version(self):
        # argparse expands percent-format strings during help rendering and,
        # starting in Python 3.14, validates them at argument registration.
        import subprocess
        script=Path(__file__).resolve().parents[1]/'src'/'player.py'
        for flag, expected in (('--help','25%'),('--version','0.1.31')):
            result=subprocess.run([sys.executable,str(script),flag],capture_output=True,text=True,timeout=15)
            self.assertEqual(result.returncode,0,result.stderr)
            self.assertIn(expected,result.stdout)
        p=parser()
        self.assertIn('25%',p.format_help())
        for spec in ('*','25%','5'):
            a=p.parse_args(['--engine','sf','--k',spec,'--audit','--depth','10','--timeout','15000'])
            self.assertEqual(a.k,parse_k(spec))
            self.assertTrue(a.audit)
    def test_only_production_flags(self):
        p=parser(); opts={o for a in p._actions for o in a.option_strings}
        for flag in ('--mode','--proposal-method','--alpha','--margin','--temperature','--beam-width','--sequential','--llm-k','--retrieve-fraction','--verify-engine','--configure'):
            self.assertNotIn(flag,opts)
            with self.subTest(flag=flag),contextlib.redirect_stderr(io.StringIO()),self.assertRaises(SystemExit): p.parse_args(['--engine','sf',flag])
        a=p.parse_args(['--engine','stockfish.exe','--device','xpu','--timeout','250','--k','10']); self.assertEqual((a.depth,a.k,a.timeout),(8,10,250)); self.assertEqual(VERSION,'0.1.31')
        for invalid in ('0','-1','101%','-1%','bad','2.5'):
            with contextlib.redirect_stderr(io.StringIO()),self.assertRaises(SystemExit): p.parse_args(['--engine','sf','--k',invalid])
    def test_engine_single_verifier(self):
        backend=SimpleNamespace(device='xpu'); a=parser().parse_args(['--engine','sf','--k','10']); verifier=object()
        with patch('player.UCI.__init__',return_value=None),patch('player.Proposer') as proposer:
            engine=Engine(a,backend,verifier); proposer.assert_called_once_with(backend,10); self.assertIs(engine.verifier,verifier); self.assertFalse(hasattr(engine,'chain'))
    def make_job(self,data=None,fallback=True):
        return SimpleNamespace(board=object(),fallback=[1] if fallback else [],data=data or {},lock=threading.Lock(),done=False,result=None,work_complete=False,deadline=1000.,budget=250,stop=threading.Event(),roots=None,k=10,depth=8,multipv=1)
    def test_engine_depth_k_limits(self):
        e=Engine.__new__(Engine); e.a=parser().parse_args(['--engine','sf']); e.proposer=object(); e.verifier=Mock(); row={'move':'e2e4','rank':1}; e.verifier.search.return_value=[row]
        for limits in ({},{'nodes':1000},{'mate':3}):
            job=self.make_job(limits)
            def run(board,proposer,verify,**kw):
                self.assertEqual(kw['k'],10); self.assertIs(proposer,e.proposer); rr=verify(['e2e4'],123); kw['publish'](rr,'guided_verified'); return dict(reason='verified',roots=['e2e4'],source='guided_verified',llm_ms=10.,verify_ms=20.)
            with patch('player.run_guided_search',side_effect=run) as rm,patch.object(e,'finish') as finish,patch.object(e,'send'),patch('player.log'):
                e.run_search(job); rm.assert_called_once(); finish.assert_called_once_with(job)
            e.verifier.search.assert_called_with(job.board,['e2e4'],1,123,8,nodes=limits.get('nodes'),mate=limits.get('mate')); self.assertEqual(job.result,([(row,None)],'guided_verified')); self.assertTrue(job.work_complete)
    def test_uci_k_option(self):
        e=UCI.__new__(UCI); e.k=5; e.option(['name','RAG','K','value','10']); self.assertEqual(e.k,10)
    def test_terminal(self):
        e=Engine.__new__(Engine); job=self.make_job(fallback=False)
        with patch('player.run_guided_search') as rm,patch.object(e,'finish'): e.run_search(job); rm.assert_not_called()
        self.assertEqual(job.result,([], 'terminal'))
    def test_watchdog_and_late_output(self):
        e=Engine.__new__(Engine); e.closing=False; e.output_lock=threading.Lock(); j=self.make_job(); j.start=time.monotonic(); j.hold=False; j.timer=None; j.fallback=[({'move':'a2a3','rank':1},None)]
        with patch.object(e,'send') as send,patch('player.log'): e.finish(j,True); e.finish(j,True)
        out=[x.args[0] for x in send.call_args_list]; self.assertEqual([x for x in out if x.startswith('bestmove')],['bestmove a2a3']); self.assertTrue(j.stop.is_set()); self.assertTrue(any('source=legal_fallback' in x for x in out)); self.assertFalse(any('score cp' in x for x in out))
    def test_no_old_imports(self):
        for name in ('RAG_providers','RAG_sargon','RAG_play','RAG_policy','RAG_residual','NanoGPT_kv','NanoGPT_policy','NanoGPT_bench','RAG_trainer'):
            self.assertNotIn(name,sys.modules)
    def test_single_search_restricted_limit(self):
        # Mock python-chess engine API, check exact root and depth/time limits.
        from types import ModuleType
        chess=ModuleType('chess'); chessengine=ModuleType('chess.engine'); chess.engine=chessengine
        class MockMove(str):
            def uci(self): return str(self)
        chess.Move=SimpleNamespace(from_uci=MockMove); chessengine.Limit=lambda **kw:kw
        board=SimpleNamespace(legal_moves=['a2a3','a2a4','b2b3']); eng=Mock(); eng.analyse.return_value=object()
        local=LocalSearch.__new__(LocalSearch); local.engine=eng; local.lock=threading.Lock(); local.closed=False
        with patch.dict(sys.modules,{'chess':chess,'chess.engine':chessengine}),patch('augment.candidate_rows',return_value=rows('a2a4')):
            rr=local.search(board,['a2a3','a2a4'],1,123,8,nodes=1000); self.assertEqual(rr[0]['move'],'a2a4'); eng.analyse.assert_called_once(); kw=eng.analyse.call_args.kwargs; self.assertEqual(kw['root_moves'],['a2a3','a2a4']); self.assertEqual(kw['multipv'],1); self.assertEqual(eng.analyse.call_args.args[1],dict(time=.123,depth=8,nodes=1000,mate=None))
            with self.assertRaises(ValueError): local.search(board,None,1,100,8)
            self.assertEqual(eng.analyse.call_count,1)

class KResolution(unittest.TestCase):
    def test_absolute_all_percent(self):
        for spec,n,expected in [(500,3,3),(5,0,0),('*',0,0),('*',1,1),('*',30,30),('0%',20,1),('50%',3,2),('25%',30,8),('12.5%',20,3),('100%',7,7),('1%',2,1)]:
            with self.subTest(spec=spec,n=n): self.assertEqual(resolve_k(spec,n),expected)
    def test_cli_and_uci_strings(self):
        for spec in ('*','25%','12.5%','500'):
            a=parser().parse_args(['--engine','sf','--k',spec,'--audit']); self.assertEqual(a.k,parse_k(spec)); self.assertTrue(a.audit)
            e=UCI.__new__(UCI); e.k=5; e.option(['name','RAG','K','value',spec]); self.assertEqual(e.k,a.k)
        for spec in ('0','-1','101%','-1%','NaN%','1e2%','%','2.5'):
            with self.assertRaises(ValueError): parse_k(spec)
    def test_effective_k_in_search_and_terminal(self):
        b=Board()
        for spec,allowed,n,k in [('*',None,4,4),('25%',None,4,1),(100,None,4,4),('50%',[Move('b2b4'),Move('a2a4')],2,1),('*',[],0,0),('*',[Move('b2b4')],1,1)]:
            j=Search(b,{} if allowed is None else {'searchmoves':allowed},250,8,spec,1)
            self.assertEqual((j.legal_n,j.k,len(j.fallback)),(n,k,k))
    def test_oversized_and_all_roots_no_new_inference(self):
        calls=[]; model=SimpleNamespace(device='cpu',batch=2,scores=lambda f,ms:(calls.extend(ms) or {m:-i for i,m in enumerate(ms)})); p=Proposer(model,capture_all=True)
        try:
            for spec,expected in [(99,4),('*',4),('25%',1),('75%',3)]:
                before=len(calls); verified=[]
                result=run_guided_search(Board(),p,lambda roots,ms:(verified.extend(roots) or rows(roots[0])),k=spec,budget_ms=1000)
                self.assertEqual(len(calls)-before,4); self.assertEqual(len(verified),expected); self.assertEqual(result['k'],expected); self.assertEqual(len(result['proposal']['all_logp']),4); self.assertEqual(result['k_requested'],parse_k(spec))
        finally: self.assertTrue(p.close())
    def test_one_root_and_empty_domain(self):
        p=Proposer(SimpleNamespace(device='cpu',batch=8,scores=lambda f,ms:{m:-1. for m in ms}))
        try:
            calls=[]
            r=run_guided_search(Board(),p,lambda roots,ms:(calls.extend(roots) or rows(*roots)),k='*',allowed=[Move('b2b4')]); self.assertEqual(calls,['b2b4']); self.assertEqual(r['k'],1)
            r=run_guided_search(Board(),p,lambda *a:self.fail('terminal searched'),k='*',allowed=[]); self.assertEqual(r['k'],0); self.assertEqual(r['source'],'terminal')
        finally: self.assertTrue(p.close())
    def test_audit_only_full_scores(self):
        p=Proposer(SimpleNamespace(device='cpu',batch=8,scores=lambda f,ms:{m:-1. for m in ms}))
        try: self.assertNotIn('all_logp',p.propose(Board()))
        finally: p.close()

class Audit(unittest.TestCase):
    def fixture(self):
        roots=['a2a3','a2a4','b2b3','b2b4']; logp={'a2a3':-2.,'a2a4':-1.,'b2b3':-4.,'b2b4':-3.}
        ref=[dict(move=m,rank=i+1,cp=c,mate=None,depth=4) for i,(m,c) in enumerate(zip(roots,[90,60,20,-10]))]
        return roots,logp,ref
    def test_overlap_coverage_regret(self):
        from audit import compare,summarize
        roots,lp,ref=self.fixture(); c=compare(roots,lp,ref,1)
        self.assertEqual([x['overlap_pct'] for x in c['curve']],[0.,100.,100*2/3,100.]); self.assertEqual([x['sf_best_in_neural_top_k'] for x in c['curve']],[False,True,True,True]); self.assertEqual(c['cp_gap_neural_top1'],30); self.assertEqual(c['curve'][1]['cp_gap_best_in_top_k'],0); self.assertEqual(c['sf_best_neural_rank'],2); self.assertAlmostEqual(sum(m['probability_given_domain'] for m in c['moves']),1)
        s=summarize([dict(status='comparable',comparison=c,k_requested=1,game={'emitted':{'move':'a2a4','source':'guided_verified'}}),dict(status='partial',comparison=None)])
        self.assertEqual(s['comparable_positions'],1); self.assertEqual(s['by_k']['2']['sf_best_coverage_pct'],100); self.assertEqual(s['cp_gap_emitted_move']['mean'],30); self.assertEqual(s['cp_gap_neural_top1']['cdf_pct']['50'],100)
    def test_overlap_example_50_percent(self):
        from audit import compare
        roots,lp,ref=self.fixture(); lp={'a2a3':-3.,'a2a4':-1.,'b2b3':-2.,'b2b4':-4.}; c=compare(roots,lp,ref,2)
        self.assertEqual(c['selected_k']['overlap_pct'],50); self.assertFalse(c['selected_k']['sf_best_in_neural_top_k'])
    def test_mates_and_bounds_excluded_from_cp(self):
        from audit import compare
        roots,lp,ref=self.fixture(); ref[0].update(cp=None,mate=2); c=compare(roots,lp,ref,4); self.assertIsNone(c['cp_gap_neural_top1']); self.assertEqual(c['selected_k']['overlap_pct'],100)
        roots,lp,ref=self.fixture(); ref[1]['lowerbound']=True; c=compare(roots,lp,ref,1); self.assertIsNone(c['cp_gap_neural_top1'])
    def test_incomplete_reference_rejected(self):
        from audit import compare
        roots,lp,ref=self.fixture()
        with self.assertRaises(ValueError): compare(roots,lp,ref[:-1],2)
        lp.pop(roots[0]);
        with self.assertRaises(ValueError): compare(roots,lp,ref,2)
    def test_parallel_audit_no_reference_leak_and_persistence(self):
        from audit import Auditor
        roots,lp,ref=self.fixture(); entered=threading.Event(); release=threading.Event(); logs=[]
        def sf(*args): entered.set(); release.wait(2); return ref
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'nanoGPT_audit.json'; verifier=Mock(); verifier.search.side_effect=sf; cfg={'comparison_group':{'depth':4,'model':'mock'}}; a=Auditor(verifier,4,1000,cfg,logs.append,path)
            try:
                key=a.begin(Board(),roots,'50%',2); self.assertTrue(entered.wait(1)); busy=a.begin(Board(),roots,2,2)
                a.complete(busy,{'all_logp':lp}); a.complete(key,{'all_logp':lp,'emitted':{'move':'a2a4','source':'guided_verified'}}); self.assertFalse(release.is_set())
            finally: release.set(); a.close()
            verifier.search.assert_called_once(); self.assertEqual(verifier.search.call_args.args[1:],(roots,4,1000,4))
            doc=json.loads(path.read_text()); ss=list(doc['sessions'].values())[0]; self.assertEqual(ss['summary']['status'],{'busy':1,'comparable':1}); self.assertEqual(ss['summary']['by_requested_k']['50%']['mean_effective_k'],2)
            b=Auditor(Mock(search=Mock(return_value=ref)),4,1000,cfg,logs.append,path); key=b.begin(Board(),roots,'*',4); b.complete(key,{'all_logp':lp}); b.close()
            doc=json.loads(path.read_text()); self.assertEqual(len(doc['sessions']),2); self.assertEqual(doc['summaries'][0]['summary']['comparable_positions'],2)
    def test_partial_and_neural_missing(self):
        from audit import Auditor
        roots,lp,ref=self.fixture(); logs=[]
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'nanoGPT_audit.json'; cfg={'comparison_group':{'depth':4}}
            for rr,game,expected in [(ref[:-1],{'all_logp':lp},'partial'),(ref,{},'neural_missing'),([dict(r,depth=3) for r in ref],{'all_logp':lp},'partial')]:
                a=Auditor(Mock(search=Mock(return_value=rr)),4,1000,cfg,logs.append,path); key=a.begin(Board(),roots,2,2); a.complete(key,game); a.close(); data=json.loads(path.read_text()); self.assertEqual(data['sessions'][a.session]['records'][0]['status'],expected)
    def test_audit_engine_does_not_change_verifier_roots(self):
        from audit import Auditor
        roots,lp,ref=self.fixture(); reference=Mock(search=Mock(return_value=ref)); final=Mock(search=Mock(return_value=rows('a2a4')))
        with tempfile.TemporaryDirectory() as d:
            a=Auditor(reference,4,1000,{'comparison_group':{'depth':4}},lambda m:None,Path(d)/'nanoGPT_audit.json'); e=Engine.__new__(Engine); e.a=parser().parse_args(['--engine','sf','--audit','--k','1']); e.auditor=a; e.verifier=final
            e.proposer=Proposer(SimpleNamespace(device='cpu',batch=8,scores=lambda f,ms:{m:lp[m] for m in ms}),1,capture_all=True); e.proposer.propose(Board()); e.closing=False; e.output_lock=threading.Lock(); j=Search(Board(),{},1000,8,1,1)
            try:
                with patch.object(e,'send') as send,patch('player.log'): e.run_search(j)
                self.assertEqual(final.search.call_args.args[1],['a2a4']); self.assertEqual(j.emitted['move'],'a2a4'); self.assertTrue(any(x.args[0]=='bestmove a2a4' for x in send.call_args_list))
            finally: e.proposer.close(); a.close()
            self.assertEqual(reference.search.call_args.args[1],roots)
            doc=json.loads((Path(d)/'nanoGPT_audit.json').read_text()); rec=doc['sessions'][a.session]['records'][0]; self.assertEqual(rec['comparison']['sf_best'],'a2a3'); self.assertEqual(rec['comparison']['emitted_sf_rank'],2)

if __name__=='__main__': unittest.main(verbosity=2)
