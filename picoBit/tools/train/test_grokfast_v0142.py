"""CPU regression of Grokfast, extension overrides and exact epoch recovery."""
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
from grokfast import GrokfastEMA, configuration


class GrokfastTests(unittest.TestCase):
    def test_filter_math(self):
        model = torch.nn.Linear(1, 1, bias=False)
        gf = GrokfastEMA(model, configuration(None, True, .5, 2.))
        model.weight.grad = torch.tensor([[2.]])
        m = gf.apply(measure=True)
        self.assertEqual(m, dict(gradient_l2=2., grokfast_ema_l2=2., grokfast_applied_gradient_l2=6.))
        self.assertEqual(model.weight.grad.item(), 6.)
        state = gf.state_dict()
        gf2 = GrokfastEMA(model, gf.config, state)
        model.weight.grad = torch.tensor([[4.]])
        gf2.apply()
        self.assertEqual(model.weight.grad.item(), 10.)
        self.assertEqual(gf2.updates, 2)
        self.assertEqual(state['ema']['weight'].item(), 2.)
        with self.assertRaises(ValueError):
            configuration(None, True, 1., 2.)
        with self.assertRaises(ValueError):
            configuration(None, True, .98, -1.)
        with self.assertRaises(ValueError):
            configuration(None, True, float('nan'), 2.)

    def test_extension_and_exact_resume(self):
        torch.set_num_threads(1)
        with tempfile.TemporaryDirectory() as temp, contextlib.redirect_stdout(io.StringIO()):
            root = Path(temp)
            db = root/'fixture.pb'; db.write_bytes(b'fixture')
            rows = [dict(id=i, fen=f'board{i} w - - 0 1', sf_cp=float(i*5-14+(i%3)*6),
                         sargon=float(i-7)) for i in range(16)]
            def features(records, label):
                mat = np.zeros((len(records), train.INPUT_DIM), dtype=np.float32)
                for j, r in enumerate(records):
                    mat[j, r['id']] = 1
                    mat[j, 768] = r['id'] % 2
                return mat
            initial = root/'initial'
            with patch.object(train, 'load_rows', return_value=(rows, {})), patch.object(train,'feature_matrix',side_effect=features):
                self.assertEqual(train.main(['--in',str(db),'--sample','16','--validation','25',
                    '--epoch','10','--batch','4','--lr','.0005','--lrmin','.0002',
                    '--weight-decay','.1','--device','cpu','--out',str(initial)]),0)
            orig = initial/'epoch-000010.pt'
            # Reproduce a v0.1.41 checkpoint without Grokfast fields; keep frozen data intact.
            orig_ck = train.read_recovery(orig)
            orig_ck.pop('grokfast_config'); orig_ck.pop('grokfast_state'); orig_ck['version']='0.1.41'
            source = initial/'legacy-epoch-000010.pt'
            train.atomic_torch_save(source,orig_ck,immutable=True)
            source_bytes = source.read_bytes()
            cache_hash = train.file_sha256(initial/train.DATASET_FILE)
            db.unlink()
            branch=root/'branch'
            cmd=['--resume',str(source),'--extend','23','--extend-learning-rate','.0001',
                 '--extend-weight-decay','.3','--grokfast','--grokfast-alpha','.98','--grokfast-beta','2']
            with patch.object(train,'load_rows',side_effect=AssertionError('resampling forbidden')), \
                    patch.object(train,'feature_matrix',side_effect=AssertionError('features forbidden')):
                self.assertEqual(train.main(cmd+['--out',str(branch)]),0)
                mid=branch/'epoch-000020.pt'; end=branch/'epoch-000023.pt'
                final=train.read_recovery(end)
                self.assertEqual(final['grokfast_config'],dict(enabled=True,alpha=.98,beta=2.))
                self.assertEqual(final['grokfast_state']['updates'],39)
                self.assertEqual(final['run_args']['weight_decay'],.3)
                group=final['optimizer_state_dict']['param_groups'][0]
                self.assertEqual(group['weight_decay'],.3)
                self.assertAlmostEqual(group['lr'],.0001,places=14)
                self.assertEqual(final['schedule_extension']['previous_weight_decay'],.1)
                self.assertAlmostEqual(final['schedule_extension']['previous_lr'],.0002)
                self.assertEqual(final['data_sha256'],orig_ck['data_sha256'])
                self.assertEqual(final['scheduler_origin_epoch'],10)
                for slots in final['optimizer_state_dict']['state'].values():
                    self.assertEqual(slots['step'].item(),69) # 30 original + 39 extension
                recs=[json.loads(x) for x in (branch/'history.jsonl').read_text().splitlines()]
                self.assertEqual([r['epoch'] for r in recs],list(range(11,24)))
                for rec in recs:
                    self.assertEqual(rec['weight_decay'],.3)
                    self.assertAlmostEqual(rec['lr'],.0001,places=14)
                    self.assertTrue(rec['grokfast_enabled'])
                    for key in ('weight_l2','gradient_l2','grokfast_ema_l2','grokfast_applied_gradient_l2','generalization_gap_cp'):
                        self.assertTrue(np.isfinite(rec[key]))
                resumed=root/'resumed'
                self.assertEqual(train.main(['--resume',str(mid),'--out',str(resumed)]),0)
                ck=train.read_recovery(resumed/end.name)
                for key in final['state_dict']:
                    self.assertTrue(torch.equal(final['state_dict'][key],ck['state_dict'][key]),key)
                self.assertEqual(final['scheduler_state_dict'],ck['scheduler_state_dict'])
                self.assertEqual(final['grokfast_state']['updates'],ck['grokfast_state']['updates'])
                for key,v in final['grokfast_state']['ema'].items():
                    self.assertTrue(torch.equal(v,ck['grokfast_state']['ema'][key]),key)
                for idx,slots in final['optimizer_state_dict']['state'].items():
                    for key,v in slots.items():
                        self.assertTrue(torch.equal(v,ck['optimizer_state_dict']['state'][idx][key]),key)
                self.assertTrue(torch.equal(final['rng']['shuffle'],ck['rng']['shuffle']))
                self.assertEqual(final['metrics'],ck['metrics'])
                # Later extension inherits Grokfast and LR, does not restart the EMA.
                onward=root/'onward'
                self.assertEqual(train.main(['--resume',str(end),'--extend','25','--out',str(onward)]),0)
                next_ck=train.read_recovery(onward/'epoch-000025.pt')
                self.assertEqual(next_ck['grokfast_state']['updates'],45)
                self.assertEqual(next_ck['grokfast_config'],final['grokfast_config'])
                self.assertEqual(next_ck['run_args']['weight_decay'],.3)
                off=root/'off'
                self.assertEqual(train.main(['--resume',str(end),'--extend','25','--no-grokfast','--out',str(off)]),0)
                off_ck=train.read_recovery(off/'epoch-000025.pt')
                self.assertFalse(off_ck['grokfast_config']['enabled'])
                self.assertIsNone(off_ck['grokfast_state'])
                with self.assertRaises(SystemExit):
                    train.main(['--resume',str(mid),'--grokfast'])
                with self.assertRaisesRegex(ValueError,'checkpoint final'):
                    train.main(['--resume',str(mid),'--extend','40','--grokfast'])
                with self.assertRaises(SystemExit):
                    train.main(cmd+['--extend-lr','cosine'])
                # Load using unchanged inference format.
                model,_=train.checkpoint_read(end)
                self.assertEqual(tuple(model(torch.zeros(2,train.INPUT_DIM)).shape),(2,))
            self.assertEqual(source.read_bytes(),source_bytes)
            self.assertEqual(train.file_sha256(initial/train.DATASET_FILE),cache_hash)


if __name__=='__main__': unittest.main()
