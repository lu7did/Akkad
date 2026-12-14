"""CPU regression: actual residual NNUE, synthetic fixed corpus, no large SQLite database."""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import torch
import train


class CheckpointTests(unittest.TestCase):
    def test_checkpoint_resume_and_export_compatibility(self):
        torch.set_num_threads(1)
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            root = Path(tmp)
            db = root/'fixture.pb'; db.write_bytes(b'fixture')
            rows = [dict(id=i, fen=f'board{i} w - - 0 1', sf_cp=float(5*i-14+(i%3)*6),
                         sargon=float(i-7)) for i in range(16)]
            def features(records, label):
                mat = np.zeros((len(records), train.INPUT_DIM), dtype=np.float32)
                for j, r in enumerate(records):
                    mat[j, r['id']] = 1
                    mat[j, 768] = r['id'] % 2
                return mat
            original = root/'original'; resumed = root/'resumed'
            with patch.object(train, 'load_rows', return_value=(rows, {})), patch.object(train,'feature_matrix', side_effect=features):
                self.assertEqual(train.main(['--in', str(db), '--sample','16','--validation','25',
                    '--epoch','21','--batch','4','--lr','0.0005','--lrmin','0.0001',
                    '--weight-decay','0.1','--device','cpu','--out',str(original)]),0)
                self.assertEqual(sorted(p.name for p in original.glob('epoch-*.pt')),
                                 ['epoch-000010.pt','epoch-000020.pt','epoch-000021.pt'])
                first = original/'epoch-000010.pt'
                first_bytes = first.read_bytes()
                final = train.read_recovery(original/'epoch-000021.pt')
                self.assertEqual(final['run_args']['weight_decay'], .1)
                self.assertEqual(final['optimizer_state_dict']['param_groups'][0]['weight_decay'], .1)
                model, ck = train.checkpoint_read(first)
                self.assertEqual(ck['epoch'],10)
                self.assertEqual(tuple(model(torch.zeros(2,train.INPUT_DIM)).shape),(2,))
                self.assertEqual(train.main(['--resume',str(first),'--out',str(resumed)]),0)
                restored = train.read_recovery(resumed/'epoch-000021.pt')
                for k,v in final['state_dict'].items(): self.assertTrue(torch.equal(v,restored['state_dict'][k]),k)
                self.assertEqual(final['scheduler_state_dict'],restored['scheduler_state_dict'])
                for idx, slots in final['optimizer_state_dict']['state'].items():
                    for k,v in slots.items():
                        self.assertTrue(torch.equal(v,restored['optimizer_state_dict']['state'][idx][k]),k)
                self.assertEqual(final['best_snapshot']['epoch'],restored['best_snapshot']['epoch'])
                for k,v in final['best_snapshot']['state_dict'].items():
                    self.assertTrue(torch.equal(v,restored['best_snapshot']['state_dict'][k]),k)
                self.assertEqual(first.read_bytes(),first_bytes)
                recs = [json.loads(s) for s in (resumed/'history.jsonl').read_text().splitlines()]
                self.assertEqual([r['epoch'] for r in recs], list(range(11,22)))
                self.assertIn('weight_l2',recs[0]); self.assertIn('generalization_gap_cp',recs[0])
                with self.assertRaisesRegex(ValueError,'weight_decay'):
                    train.main(['--resume',str(first),'--weight-decay','0.2','--out',str(root/'wrong')])
                self.assertFalse((root/'wrong').exists())
                with self.assertRaisesRegex(ValueError,'best.pt'):
                    train.main(['--resume',str(original/'best.pt'),'--out',str(root/'bad')])
            # Legacy standalone checkpoint: without a manifest/cache, deterministic
            # reconstruction must still reject changed data.
            legacy = root/'legacy'; legacy.mkdir()
            legacy_ck = train.read_recovery(first)
            legacy_ck.pop('prepared_dataset_sha256', None)
            legacy_ck.pop('scheduler_origin_epoch', None)
            legacy_ck.pop('schedule_extension', None)
            legacy_ck['version'] = '0.1.40'
            train.atomic_torch_save(legacy/'epoch-000010.pt', legacy_ck)
            altered = [dict(r, sf_cp=r['sf_cp']+1) for r in rows]
            with patch.object(train,'load_rows',return_value=(altered,{})):
                with self.assertRaisesRegex(ValueError,'corpus'):
                    train.main(['--resume',str(legacy/'epoch-000010.pt'),'--out',str(root/'changed')])
            self.assertFalse((root/'changed').exists())

    def test_atomic_immutable_and_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'epoch-000010.pt'
            train.atomic_torch_save(p, {'epoch':10}, immutable=True)
            old=p.read_bytes()
            with self.assertRaises(FileExistsError):
                train.atomic_torch_save(p, {'epoch':11}, immutable=True)
            with patch.object(train.torch,'save',side_effect=OSError('synthetic failure')):
                with self.assertRaises(OSError): train.atomic_torch_save(p, {'epoch':11})
            self.assertEqual(p.read_bytes(),old)
            self.assertFalse(p.with_suffix('.pt.part').exists())

if __name__ == '__main__': unittest.main()
