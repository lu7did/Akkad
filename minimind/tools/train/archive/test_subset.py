#!/usr/bin/env python3
"""Sampling regression tests; no GPU, model weights or third-party libraries needed."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from train_sft import index_split, parser
from chess_sft import fields


def make_record(i):
    # Structurally valid expanded FENs for testing indexing, not chess legality.
    # Encode i in base 3 using a small part of the board.
    digits=[]
    for _ in range(12):
        digits.append('.PN'[i%3]); i//=3
    fen='k'+'.'*25+''.join(digits)+'.'*25+'K w - -'
    return {'conversations':[{'role':'user','content':fen},{'role':'assistant','content':'e2e4'}]}


class SubsetTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/'dataset.jsonl'
        self.by_offset={}
        with self.path.open('wb') as f:
            for i in range(12000):
                record=make_record(i//2) # duplicate FENs intentionally
                self.by_offset[f.tell()]=(i,fields(record)[0])
                f.write((json.dumps(record)+'\n').encode())

    def split(self,n=1000,subset_seed=42):
        with contextlib.redirect_stdout(io.StringIO()):
            tr,va,digest=index_split(self.path,20,42,n,subset_seed)
        return list(tr),list(va),digest

    def test_sample_and_shuffle(self):
        tr,va,digest=self.split()
        combined=tr+va
        self.assertEqual(len(combined),1000)
        self.assertEqual(len(set(combined)),1000)
        self.assertEqual(digest,hashlib.sha256(self.path.read_bytes()).hexdigest())
        self.assertNotEqual(tr,sorted(tr)); self.assertNotEqual(va,sorted(va))
        self.assertTrue(160<len(va)<240)
        # Sample from every decile, not merely first N records.
        self.assertEqual({self.by_offset[o][0]//1200 for o in combined},set(range(10)))
        self.assertEqual((tr,va,digest),self.split())

    def test_fen_partition_across_subsets(self):
        tr,va,_=self.split(); tr2,va2,_=self.split(subset_seed=43)
        self.assertNotEqual(set(tr+va),set(tr2+va2))
        fen=lambda offsets:{self.by_offset[o][1] for o in offsets}
        self.assertFalse(fen(tr+tr2)&fen(va+va2))

    def test_small_source_and_default(self):
        tr,va,_=self.split(100000)
        self.assertEqual(set(tr+va),set(self.by_offset))
        self.assertNotEqual(tr,sorted(tr)); self.assertNotEqual(va,sorted(va))
        self.assertEqual(parser().parse_args(['--in','a','--out','b']).subset,100000)

    def test_malformed_outside_subset_rejected(self):
        with self.path.open('ab') as f: f.write(b'{broken}\n')
        with self.assertRaisesRegex(ValueError,'JSONL line 12001'):
            self.split(10)

    def test_missing_source(self):
        with self.assertRaisesRegex(FileNotFoundError,'SFT JSONL not found'):
            index_split(self.path.with_suffix('.missing'),20,42,100)

if __name__=='__main__': unittest.main(verbosity=2)
