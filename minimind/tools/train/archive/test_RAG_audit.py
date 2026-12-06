import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from RAG_audit import compare, stats, command, write_report, output_path, ROOT

class AuditTests(unittest.TestCase):
    def test_cp(self):
        self.assertEqual(compare({'cp':30},{'cp':-20})['cp_loss'],50)
        self.assertEqual(compare({'cp':30},{'cp':50})['cp_delta'],-20)
        self.assertEqual(compare({'cp':30},{'cp':50})['cp_loss'],0)
    def test_missing_and_bounds(self):
        self.assertIsNone(compare({'cp':30,'lowerbound':True},{'cp':0})['cp_loss'])
        self.assertIsNone(compare({'cp':30},None)['cp_loss'])
    def test_mates(self):
        self.assertEqual(compare({'mate':2},{'mate':-3})['mate_outcome'],'winning_mate->losing_mate')
        self.assertIsNone(compare({'mate':2},{'cp':300})['cp_loss'])
    def test_stats(self):
        s=stats([dict(legal=True,hit=True,wall_ms=100,nodes=1000,cp_loss=0),dict(legal=True,hit=False,wall_ms=300,nodes=2000,cp_loss=50),dict(error='fail')])
        self.assertEqual(s['accuracy'],.5); self.assertAlmostEqual(s['overall_hit_rate'],1/3)
        self.assertEqual(s['mean_cp_loss'],25); self.assertEqual(s['provider_nodes_per_wall_second'],7500)
        self.assertEqual(s['errors'],1); self.assertEqual(s['node_coverage'],2)
        self.assertIsNone(stats([])['mean_cp_loss'])
    def test_argv(self):
        a=SimpleNamespace(python='python',play='RAG_play.py',weights='some path/best.pt',engine='stockfish',tokenizer='tok',device='cpu',depth=8,timeout=5000,configure='config.json',k=5)
        argv=command(a); self.assertEqual(argv[argv.index('--weights')+1],str(Path(a.weights).resolve()))
        self.assertEqual(argv[argv.index('--k')+1],'5')
    def test_report(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'report.json'; write_report(p,{'test':True}); self.assertEqual(json.loads(p.read_text()),{'test':True})
        with self.assertRaises(ValueError): output_path(SimpleNamespace(out='../outside.json'),'test')
    def test_bk_reference(self):
        spec=importlib.util.spec_from_file_location('bk',Path(__file__).with_name('RAG_Bratko-Kopec.py')); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        self.assertEqual(len(mod.EPD.splitlines()),24); self.assertEqual(len(mod.LEVERS),12)
        try: import chess
        except ImportError: self.skipTest('python-chess not installed: EPD legality not tested')
        for line in mod.EPD.splitlines():
            board,ops=chess.Board.from_epd(line); self.assertTrue(board.is_valid()); self.assertTrue(all(m in board.legal_moves for m in ops['bm']))

if __name__=='__main__': unittest.main()
