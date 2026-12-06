"""Offline regression checks; real chess checks run when python-chess is available."""
import json
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'src'))
from RAG_common import fen_key, unique_sample, quotas, classify, board_from_key
from RAG_split import counts
from decimal import Decimal

class DataTests(unittest.TestCase):
    def test_quotas(self):
        rng=random.Random(9)
        for _ in range(200):
            sizes={str(i):rng.randint(1,100) for i in range(10)}
            n=rng.randint(0,sum(sizes.values()))
            q=quotas(sizes,n,rng.random())
            self.assertEqual(sum(q.values()),n)
            self.assertTrue(all(0<=q[k]<=sizes[k] for k in q))
        self.assertEqual(quotas({'a':90,'b':10},20,0),{'a':18,'b':2})
    def test_counts(self):
        self.assertEqual(counts(101,list(map(Decimal,['70','20','10']))),[71,20,10])
    def test_pipeline(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); src=root/'master.jsonl'
            rows=[]
            for i in range(200):
                layout=list('.'*64); layout[4]='k'; layout[60]='K'; layout[8+i%48]='P'; layout[8+(i//48+10)%48]='p'
                rows.append({'fen':''.join(layout)+' w - -','id':i,'teacher':{'move':'e2e4'}})
            # Synthetic boards for serialization and sampling only, not legality.
            src.write_text(''.join(json.dumps(x)+'\n' for x in rows+rows),encoding='utf8')
            original=src.read_bytes()
            def call(script,*args,ok=True):
                result=subprocess.run([sys.executable,str(HERE/script),*map(str,args)],capture_output=True)
                self.assertEqual(result.returncode==0,ok,result.stderr.decode(errors='replace'))
            def read(p): return [json.loads(x) for x in p.read_text().splitlines()]
            a=root/'a.jsonl'; b=root/'b.jsonl'
            call('RAG_prepare.py','--in',src,'--out',a,'--sample',100)
            call('RAG_prepare.py','--in',src,'--out',b,'--sample',100)
            self.assertEqual(a.read_bytes(),b.read_bytes())
            call('RAG_prepare.py','--in',src,'--out',a,'--sample',100)
            self.assertEqual(len(read(a)),100)
            call('RAG_prepare.py','--in',src,'--out',b,'--sample',100,'--seed',43)
            self.assertNotEqual(a.read_bytes(),b.read_bytes())
            t,v,u=[root/(x+'.jsonl') for x in ('train','valid','audit')]
            args=['--in',a,'--sample',100,'--train',t,'--validate',v,'--audit',u]
            call('RAG_split.py',*args)
            sets=[{fen_key(x) for x in read(p)} for p in (t,v,u)]
            self.assertEqual(list(map(len,sets)),[70,20,10]); self.assertEqual(len(set.union(*sets)),100)
            self.assertTrue(all('teacher' in x for p in (t,v,u) for x in read(p)))
            old=t.read_bytes(); call('RAG_split.py',*args,'--pct_train',71,ok=False); self.assertEqual(old,t.read_bytes())
            call('RAG_prepare.py','--in',src,'--out',src,'--sample',10,ok=False)
            call('RAG_prepare.py','--in',src,'--out',a,'--sample',999,ok=False)
            self.assertEqual(src.read_bytes(),original)
    def test_fen(self):
        self.assertEqual(fen_key({'fen':'8/8/8/8/8/8/8/8 w - - 0 1'}),'.'*64+' w - -')
    def test_real_chess_extract(self):
        try: import chess
        except ImportError: self.skipTest('python-chess unavailable')
        rng=random.Random(42)
        with tempfile.TemporaryDirectory() as td:
            src=Path(td)/'input.jsonl'; out=Path(td)/'output.jsonl'; rows=[]
            for _ in range(20):
                b=chess.Board()
                for i in range(70):
                    if b.is_game_over(): break
                    rows.append({'fen':b.fen(en_passant='fen')})
                    b.push(rng.choice(list(b.legal_moves)))
            src.write_text(''.join(json.dumps(r)+'\n' for r in rows))
            result=subprocess.run([sys.executable,str(HERE/'RAG_extract.py'),'--in',str(src),'--out',str(out),'--extract','100','--presample','500'],capture_output=True)
            self.assertEqual(result.returncode,0,result.stderr.decode(errors='replace'))
            result=[json.loads(x) for x in out.read_text().splitlines()]
            self.assertEqual(len(result),100); self.assertEqual(len({fen_key(x) for x in result}),100)
            self.assertTrue(all(x['stratum']==classify(board_from_key(fen_key(x))) for x in result))
if __name__=='__main__': unittest.main(verbosity=2)
