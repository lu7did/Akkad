"""Regression for v0.1.41 extension, legacy migration and frozen corpus."""
import contextlib
import io
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import torch
import train


class ExtensionTests(unittest.TestCase):
    def test_extension_and_resume(self):
        torch.set_num_threads(1)
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            root = Path(tmp)
            db = root/'fixture.pb'
            rows = [dict(id=i, fen=f'board{i} w - - 0 1', sf_cp=float(i*5-14+(i%3)*6),
                         sargon=float(i-7)) for i in range(16)]
            with sqlite3.connect(db) as c:
                c.execute('CREATE TABLE positions(id INTEGER PRIMARY KEY, fen TEXT, teacher_cp REAL, teacher_mate INTEGER, teacher_at TEXT)')
                c.executemany('INSERT INTO positions VALUES(?,?,?,NULL,?)',
                              [(r['id'], r['fen'], r['sf_cp'], 'yes') for r in rows])
            class Board:
                turn = train.chess.WHITE
                def __init__(self, fen): self.fen = fen
                def is_valid(self): return True
            def features(records, label):
                mat = np.zeros((len(records), train.INPUT_DIM), dtype=np.float32)
                for j, r in enumerate(records):
                    mat[j, r['id']] = 1
                    mat[j, 768] = r['id'] % 2
                return mat
            def start(out):
                with patch.object(train, 'load_rows', return_value=(rows, {})), patch.object(train, 'feature_matrix', side_effect=features):
                    self.assertEqual(train.main(['--in', str(db), '--sample','16','--validation','25',
                        '--epoch','10','--batch','4','--lr','0.0005','--lrmin','0.0001',
                        '--weight-decay','0.1','--device','cpu','--out',str(out)]),0)
            start(root/'initial')
            initial = root/'initial'/'epoch-000010.pt'
            initial_bytes = initial.read_bytes()
            initial_ck = train.read_recovery(initial)
            self.assertEqual(initial_ck['scheduler_state_dict']['last_epoch'], 10)
            self.assertAlmostEqual(initial_ck['optimizer_state_dict']['param_groups'][0]['lr'], .0001)
            with self.assertRaisesRegex(ValueError,'mayor'):
                train.main(['--resume',str(initial),'--extend','10','--out',str(root/'bad1')])
            with self.assertRaisesRegex(ValueError,'no quedan'):
                train.main(['--resume',str(initial),'--out',str(root/'bad2')])
            with self.assertRaisesRegex(ValueError,'weight_decay'):
                train.main(['--resume',str(initial),'--extend','23','--weight-decay','.2','--out',str(root/'bad3')])
            # Real SQLite lookup of exact IDs with synthetic Board/evaluator; no sampling.
            legacy = root/'legacy'; legacy.mkdir()
            old = dict(initial_ck)
            for key in ('prepared_dataset_sha256','scheduler_origin_epoch','schedule_extension'):
                old.pop(key,None)
            old['version']='0.1.40'
            old_path=legacy/initial.name
            train.atomic_torch_save(old_path,old)
            (legacy/'manifest.json').write_bytes((initial.parent/'manifest.json').read_bytes())
            old_bytes = old_path.read_bytes()
            direct = root/'direct'
            with patch.object(train,'load_rows',side_effect=AssertionError('random sampling forbidden')), \
                    patch.object(train.chess,'Board',Board), \
                    patch.object(train,'evaluate_sargon',side_effect=lambda b: float(int(b.fen.split()[0][5:])-7)), \
                    patch.object(train,'feature_matrix',side_effect=features):
                self.assertEqual(train.main(['--resume',str(old_path),'--extend','23','--out',str(direct)]),0)
            final_path=direct/'epoch-000023.pt'
            final=train.read_recovery(final_path)
            mid=direct/'epoch-000020.pt'
            self.assertEqual(final['run_args']['epoch'],23)
            self.assertEqual(final['scheduler_origin_epoch'],10)
            self.assertEqual(final['scheduler_state_dict']['last_epoch'],13)
            self.assertEqual(final['schedule_extension']['mode'],'constant')
            self.assertEqual(final['data_sha256'],initial_ck['data_sha256'])
            self.assertEqual(final['rng']['shuffle'].dtype, initial_ck['rng']['shuffle'].dtype)
            hist=[json.loads(x) for x in (direct/'history.jsonl').read_text().splitlines()]
            self.assertEqual([x['epoch'] for x in hist],list(range(11,24)))
            self.assertTrue(all(abs(x['lr']-.0001)<1e-14 for x in hist))
            self.assertEqual(initial.read_bytes(),initial_bytes)
            self.assertEqual(old_path.read_bytes(),old_bytes)
            self.assertGreaterEqual(final['best_snapshot']['epoch'],1)
            self.assertLessEqual(final['best_snapshot']['validation_combined_mae_cp'],initial_ck['best_snapshot']['validation_combined_mae_cp'])
            # Source database is unnecessary for a cached resume.
            db.unlink()
            resumed=root/'resumed'
            with patch.object(train,'load_rows',side_effect=AssertionError('sampling forbidden')), \
                    patch.object(train,'recover_selected_rows',side_effect=AssertionError('SQLite forbidden')), \
                    patch.object(train,'feature_matrix',side_effect=AssertionError('feature recompute forbidden')), \
                    patch.object(train,'fit_calibration',side_effect=AssertionError('calibration forbidden')):
                self.assertEqual(train.main(['--resume',str(mid),'--out',str(resumed)]),0)
                restored=train.read_recovery(resumed/final_path.name)
                for key,v in final['state_dict'].items(): self.assertTrue(torch.equal(v,restored['state_dict'][key]),key)
                self.assertEqual(final['scheduler_state_dict'],restored['scheduler_state_dict'])
                for idx, slots in final['optimizer_state_dict']['state'].items():
                    for key,v in slots.items(): self.assertTrue(torch.equal(v,restored['optimizer_state_dict']['state'][idx][key]),key)
                self.assertTrue(torch.equal(final['rng']['shuffle'],restored['rng']['shuffle']))
                with self.assertRaisesRegex(ValueError,'checkpoint final'):
                    train.main(['--resume',str(mid),'--extend','30','--out',str(root/'bad4')])
                # Repeat extension from the new final, using both alternate policies.
                for policy,end,first in [('cosine',0.,.0001),('restart',.0001,.0005)]:
                    branch=root/policy
                    self.assertEqual(train.main(['--resume',str(final_path),'--extend','30','--extend-lr',policy,'--out',str(branch)]),0)
                    ck=train.read_recovery(branch/'epoch-000030.pt')
                    self.assertEqual(ck['scheduler_origin_epoch'],23)
                    self.assertEqual(ck['schedule_extension']['start_lr'],first)
                    self.assertAlmostEqual(ck['optimizer_state_dict']['param_groups'][0]['lr'],end)
                    self.assertEqual(ck['data_sha256'],final['data_sha256'])
                    self.assertEqual(ck['scheduler_state_dict']['last_epoch'],7)
            # An edited or truncated cache cannot be used.
            cache=direct/train.DATASET_FILE
            with cache.open('ab') as fh: fh.write(b'corrupt')
            with self.assertRaisesRegex(ValueError,'SHA256'):
                train.main(['--resume',str(mid),'--out',str(root/'badcache')])
            self.assertFalse((root/'badcache').exists())

if __name__=='__main__': unittest.main()
