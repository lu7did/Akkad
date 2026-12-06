"""Offline protocol and scheduling tests. No live engine, network or GPU required."""
import io, json, contextlib, sys, tempfile, threading, time, types, unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
import RAG_providers as p
import RAG_play as play

class Move:
    def __init__(self,s): self.s=s; self.promotion=None
    def uci(self): return self.s
    def __hash__(self): return hash(self.s)
    def __eq__(self,o): return isinstance(o,Move) and self.s==o.s
    @staticmethod
    def from_uci(s):
        if len(s) not in (4,5): raise ValueError(s)
        return Move(s)
class Legal(list):
    def count(self): return len(self)
class Board:
    turn=True
    def __init__(self): self.legal_moves=Legal([Move('e2e4'),Move('d2d4'),Move('g1f3')])
    def is_capture(self,m): return False
    def copy(self): return self
    def fen(self,**kw): return 'rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1'
FAKE=types.SimpleNamespace(Move=Move,Board=Board)
def spec(kind,latency=0,throttle=0,timeout=100): return dict(type=kind,depth=8,timeout=timeout,latency=latency,throttle=throttle)
def row(move): return dict(move=move,rank=1,cp=25,mate=None,depth=8,nodes=100)

class Tests(unittest.TestCase):
    def setUp(self): self.mod=patch.dict(sys.modules,{'chess':FAKE}); self.mod.start()
    def tearDown(self): self.mod.stop()
    def test_http_shapes_and_perspective(self):
        f=Board().fen(); data=dict(type='bestmove',fen=f,move='e2e4',centipawns='42')
        self.assertEqual(p.remote_rows('chess-api',data,f,False,8)[0]['cp'],-42)
        with self.assertRaises(ValueError): p.remote_rows('chess-api',data,'other',True,8)
        d=dict(success=True,bestmove='bestmove e2e4 ponder e7e5',mate='-3',evaluation=None)
        self.assertEqual(p.remote_rows('stockfish-online',d,f,False,8)[0]['mate'],3)
        d.update(mate=None,evaluation=1.36)
        self.assertEqual(p.remote_rows('stockfish-online',d,f,True,8)[0]['cp'],136)
    def test_config(self):
        self.assertEqual(p.load_config(None,'fish')['providers'][0]['latency'],0)
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'c.json'; f.write_text('{"providers":[],"k":5}')
            self.assertEqual(p.load_config(f)['providers'],[])
            f.write_text('{"providers":[{"type":"stockfish"},{"type":"stockfish"}]}')
            with self.assertRaises(ValueError): p.load_config(f)
    def test_pacing_and_throttle(self):
        now=[10.]; c=p.ProviderChain(dict(k=5,providers=[spec('chess-api',100,1000),spec('stockfish')]),clock=lambda:now[0])
        def call(s,*args):
            if s['type']=='chess-api': raise HTTPError('https://test',429,'limit',None,None)
            return [row('e2e4')]
        with patch.object(c,'call',side_effect=call) as m:
            self.assertEqual(c.retrieve(Board())['source'],'stockfish'); self.assertEqual(m.call_count,2)
            now[0]+=.2; self.assertEqual(c.retrieve(Board())['source'],'stockfish'); self.assertEqual(m.call_count,3)
            now[0]+=1; c.retrieve(Board()); self.assertEqual(m.call_count,5)
        c.close()
    def test_latency_and_first_success(self):
        now=[1.]; c=p.ProviderChain(dict(k=5,providers=[spec('chess-api',1000),spec('stockfish')]),clock=lambda:now[0])
        with patch.object(c,'call',return_value=[row('d2d4'),row('d2d4'),row('z9z9')]) as m:
            self.assertEqual(len(c.retrieve(Board())['candidates']),1); self.assertEqual(m.call_count,1)
            self.assertEqual(c.retrieve(Board())['source'],'stockfish')
        c.close()
    def test_fallback_and_searchmoves(self):
        c=p.ProviderChain(dict(k=5,providers=[])); b=Board()
        self.assertEqual(c.retrieve(b,roots=[Move('g1f3')])['candidates'][0]['move'],'g1f3')
        self.assertEqual(c.retrieve(b,roots=[])['candidates'],[])
        self.assertTrue(all(r['cp'] is None for r in c.retrieve(b)['candidates']))
    def test_timeout_next_slot(self):
        c=p.ProviderChain(dict(k=5,providers=[spec('chess-api',timeout=20),spec('stockfish',timeout=100)]))
        def call(s,*args):
            if s['type']=='chess-api': time.sleep(.12)
            return [row('e2e4')]
        with patch.object(c,'call',side_effect=call):
            t=time.monotonic(); self.assertEqual(c.retrieve(Board())['source'],'stockfish'); self.assertLess(time.monotonic()-t,.11)
        c.close()
    def test_go_parser(self):
        b=Board(); data,t,d=play.parse_go('searchmoves e2e4 g1f3 movetime 50 depth 3'.split(),b,1000,8)
        self.assertEqual((t,d,len(data['searchmoves'])),(50,3,2))
    def test_uci_policy_and_exactly_one_bestmove(self):
        c=p.ProviderChain(dict(k=5,providers=[])); args=types.SimpleNamespace(k=None,timeout=500,depth=8)
        u=play.UCI(args,c,None,None,'cpu'); output=[]; u.send=output.append
        job=play.Search(Board(),{},500,8,5,2)
        with patch.object(play,'rank_candidates',side_effect=lambda m,t,f,moves,d:[(x,1. if x=='g1f3' else 0.) for x in sorted(moves,key=lambda x:x!='g1f3')]):
            u.run_search(job); u.finish(job,True)
        self.assertEqual([x for x in output if x.startswith('bestmove')],['bestmove g1f3']); self.assertEqual(len([x for x in output if x.startswith('info')]),2)
        c.close()
    def test_stop_and_late_result(self):
        c=p.ProviderChain(dict(k=5,providers=[])); u=play.UCI(types.SimpleNamespace(k=None,timeout=500,depth=8),c,None,None,'cpu'); output=[]; u.send=output.append
        job=play.Search(Board(),{'ponder':True},500,8,5,1); u.finish(job); self.assertEqual(output,[])
        u.finish(job,True); u.run_search(job); self.assertEqual(len([x for x in output if x.startswith('bestmove')]),1); c.close()

if __name__=='__main__': unittest.main()
