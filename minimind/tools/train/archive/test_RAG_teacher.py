"""Offline tests; real UCI integration additionally requires python-chess and Stockfish."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
import RAG_retriever as r
import RAG_teach as t

FEN='rnbqkbnrpppppppp................................PPPPPPPPRNBQKBNR w KQkq -'

class Score:
    def __init__(self,cp=None,mate=None): self.cp,self.distance=cp,mate
    def score(self): return self.cp
    def mate(self): return self.distance
class Pov:
    def __init__(self,white): self.white=white
    def pov(self,turn):
        s=self.white
        return s if turn else Score(None if s.cp is None else -s.cp,None if s.distance is None else -s.distance)
class Move:
    def __init__(self,m): self.m=m; self.promotion=None
    def uci(self): return self.m
class Board:
    turn=False
    def __init__(self): self.legal_moves=[Move('e7e5'),Move('d7d5')]
    def is_capture(self,m): return False
class Provider:
    def __init__(self,*args,**kwargs): pass
    def close(self): pass
    def __enter__(self): return self
    def __exit__(self,*args): pass

def teacher(cp=30):
    return dict(perspective='side_to_move',best_move='e2e4',candidates=[dict(move='e2e4',cp=cp,mate=None,rank=1)])

class Tests(unittest.TestCase):
    def test_perspective(self):
        self.assertEqual(r.score_fields(Pov(Score(45)),False),{'cp':-45,'mate':None})
        self.assertEqual(r.score_fields(Pov(Score(mate=3)),False),{'cp':None,'mate':-3})
    def test_rank_legal(self):
        b=Board(); m,n=b.legal_moves
        rows=r.candidate_rows([dict(multipv=2,pv=[n],score=Pov(Score(15))),dict(multipv=1,pv=[m],score=Pov(Score(-30))),dict(multipv=3,pv=[m],score=Pov(Score(30))),dict(multipv=4,pv=[Move('a1a8')],score=Pov(Score(0)))],b)
        self.assertEqual([(x['move'],x['rank'],x['cp']) for x in rows],[('e7e5',1,30),('d7d5',2,-15)])
    def test_emergency(self):
        b=Board(); rows=r.emergency_candidates(b,5)
        self.assertEqual(len(rows),2); self.assertTrue(all(x['cp'] is None for x in rows))
        b.legal_moves=[]; self.assertEqual(r.emergency_candidates(b,5),[])
    def test_resume_override(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); path=root/'input.jsonl'; original=[dict(fen=FEN,tag=i) for i in range(3)]; original[0]['teacher']=teacher(10)
            path.write_text(''.join(t.encode(x) for x in original),encoding='utf8'); before=path.read_bytes()
            argv=['RAG_teach.py','--in',str(path),'--engine','fake','--workers','1']
            with patch.object(t,'ROOT',root),patch.object(t,'engine_path',return_value='fake'),patch.object(t,'StockfishRetriever',Provider),contextlib.redirect_stderr(io.StringIO()):
                with patch.object(sys,'argv',argv),patch.object(t,'teach_row',side_effect=[teacher(20),RuntimeError('test interruption')]):
                    with self.assertRaises(RuntimeError): t.main()
                self.assertEqual(path.read_bytes(),before)
                with patch.object(sys,'argv',argv+['--resume']),patch.object(t,'teach_row',return_value=teacher(30)) as call:
                    t.main(); self.assertEqual(call.call_count,1)
                rows=[json.loads(x) for x in path.read_text().splitlines()]
                self.assertEqual([x['teacher']['candidates'][0]['cp'] for x in rows],[10,20,30])
                with patch.object(sys,'argv',argv+['--override']),patch.object(t,'teach_row',return_value=teacher(40)) as call:
                    t.main(); self.assertEqual(call.call_count,3)
                self.assertFalse(list((root/'data').glob('*.resume.jsonl')))
    def test_parallel_persistent_workers(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); path=root/'input.jsonl'
            path.write_text(''.join(t.encode(dict(fen=FEN,tag=i)) for i in range(8)),encoding='utf8')
            instances=[]; barrier=threading.Barrier(2); guard=threading.Lock()
            class ParallelProvider:
                def __init__(self,*args,**kwargs):
                    self.calls=0; self.closed=False; self.options=kwargs
                    with guard: instances.append(self)
                def close(self): self.closed=True
            def evaluate(row,provider,k):
                provider.calls+=1
                if provider.calls==1: barrier.wait(timeout=5)
                return teacher(row['tag'])
            argv=['RAG_teach.py','--in',str(path),'--engine','fake']
            with patch.object(t,'ROOT',root),patch.object(t,'engine_path',return_value='fake'),patch.object(t,'StockfishRetriever',ParallelProvider),patch.object(t,'teach_row',side_effect=evaluate),patch.object(sys,'argv',argv),contextlib.redirect_stderr(io.StringIO()):
                t.main()
            self.assertEqual(len(instances),2)
            self.assertEqual(sum(x.calls for x in instances),8)
            self.assertTrue(all(x.closed and x.options==dict(threads=4,hash_mb=128) for x in instances))
            rows=[json.loads(x) for x in path.read_text().splitlines()]
            self.assertEqual([x['teacher']['candidates'][0]['cp'] for x in rows],list(range(8)))
    def test_missing_engine(self):
        with self.assertRaises(ValueError): r.engine_path('this-engine-does-not-exist-982376')

if __name__=='__main__': unittest.main()
