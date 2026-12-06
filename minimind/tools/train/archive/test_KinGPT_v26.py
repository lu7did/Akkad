"""Production CLI and delegation regression; no weights or external engine required."""
import contextlib
import io
import sys
import threading
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from KinGPT_play import Engine, parser, PROPOSAL_METHOD, VERSION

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
        self.assertEqual(PROPOSAL_METHOD,'exact')
        self.assertEqual(VERSION,'0.1.26')

    def test_fixed_proposer(self):
        backend=SimpleNamespace(device='xpu'); a=parser().parse_args([])
        with patch('KinGPT_play.UCI.__init__',return_value=None),patch('KinGPT_play.Proposer') as proposer:
            engine=Engine(a,object(),backend,object())
            proposer.assert_called_once_with(backend,5,'exact')
            self.assertIs(engine.proposer,proposer.return_value)

    def make_job(self,data=None,fallback=True):
        return SimpleNamespace(board=object(),fallback=[1] if fallback else [],data=data or {},lock=threading.Lock(),done=False,result=None,work_complete=False,deadline=1000.,budget=250,stop=threading.Event(),roots=None,k=5,depth=8)

    def test_augment_is_only_normal_path(self):
        e=Engine.__new__(Engine); e.a=parser().parse_args([]); e.proposer=object(); e.chain=SimpleNamespace(); e.verifier=SimpleNamespace()
        job=self.make_job(); rows=[{'move':'e2e4','rank':1}]
        def run(*args):
            self.assertEqual(args[1],'augment'); self.assertIs(args[2],e.proposer); self.assertTrue(args[-1])
            args[10](rows,'augment_verified')
            return dict(reason='verified',roots=['e2e4'],source='augment_verified')
        with patch('KinGPT_play.run_mode',side_effect=run) as rm,patch.object(e,'finish') as finish,patch.object(e,'send'),patch('KinGPT_play.log'):
            e.run_search(job)
            rm.assert_called_once(); finish.assert_called_once_with(job)
        self.assertEqual(job.result,([(rows[0],None)],'augment_verified')); self.assertTrue(job.work_complete)

    def test_explicit_nodes_mate_limit_preserved(self):
        e=Engine.__new__(Engine); e.a=parser().parse_args([])
        rows=[{'move':'e2e4','rank':1}]
        for limits in ({'nodes':1000},{'mate':3}):
            job=self.make_job(limits)
            with patch('KinGPT_play.run_mode') as rm,patch.object(e,'finish'),patch('KinGPT_play.log'),patch('KinGPT_play.time.monotonic',return_value=0):
                from unittest.mock import Mock
                e.chain=Mock(); e.chain.retrieve.return_value={'candidates':rows,'source':'stockfish'}
                e.run_search(job); rm.assert_not_called()
                self.assertEqual(e.chain.retrieve.call_args.args[-2:],(limits.get('nodes'),limits.get('mate')))
                self.assertEqual(job.result,([(rows[0],None)],'stockfish_provider_first'))

    def test_terminal(self):
        e=Engine.__new__(Engine); job=self.make_job(fallback=False)
        with patch('KinGPT_play.run_mode') as rm,patch.object(e,'finish'):
            e.run_search(job); rm.assert_not_called()
        self.assertEqual(job.result,([], 'terminal'))

if __name__=='__main__': unittest.main(verbosity=2)
