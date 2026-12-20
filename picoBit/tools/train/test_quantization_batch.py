"""Synthetic end-to-end tests: persisted payloads, MON restart and comparison."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import types
import unittest
from unittest.mock import patch
import numpy as np

from test_quantization import params
from quantization import MODES


class FakeTensor:
    def __init__(self,x): self.x=x
    def cpu(self): return self
    def numpy(self): return self.x


class BatchTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.run=self.root/'run'; self.run.mkdir()
        self.out=self.run/'quantization'
        self.p=params()
        self.x=np.zeros((12,781),np.float32)
        rng=np.random.default_rng(64)
        for r in self.x: r[rng.choice(781,32,replace=False)]=1
        self.rows=[dict(id=i,fen=f'fen-{i}',sf_cp=float(i*13-80),sargon=float(i*6-40)) for i in range(12)]
        self.cfg=dict(sargon_sha256='test-sargon',alpha=self.p['alpha'],beta=self.p['beta'],
                      clip_cp=self.p['clip'],input_dim=781,hidden=64)
        self.ck=dict(config=self.cfg,selection_criterion='min_validation_combined_mae_cp',epoch=21,
                     validation_combined_mae_cp=0.)
        def measures(rows,pred,alpha,beta,clip):
            sf=np.clip([r['sf_cp'] for r in rows],-clip,clip)
            sc=np.clip(np.array([r['sargon'] for r in rows])*alpha+beta,-clip,clip)
            def metrics(x): return dict(mae_cp=float(np.abs(x-sf).mean()),rmse_cp=float(np.sqrt(np.mean((x-sf)**2))))
            return dict(sargon_cal=metrics(sc),sargon_plus_nnue=metrics(sc+pred))
        fake_train=types.ModuleType('train')
        fake_train.__dict__.update(INPUT_DIM=781,VERSION='test',
            checkpoint_read=lambda path:(None,self.ck),fen_to_features=None,predict_np=None,
            measures=measures,evaluate_sargon=None,
            read_prepared=lambda path,recovered:dict(val_rows=self.rows,xva=FakeTensor(self.x)))
        fake_chess=types.ModuleType('chess')
        with patch.dict(sys.modules,{'train':fake_train,'chess':fake_chess}):
            spec=importlib.util.spec_from_file_location('export_batch_test',Path(__file__).with_name('export.py'))
            export=importlib.util.module_from_spec(spec); spec.loader.exec_module(export)
            fake_train.predict_np=lambda model,x,device,batch:export.infer_fp32(x,self.p)
            with patch.dict(sys.modules,{'export':export}):
                spec=importlib.util.spec_from_file_location('batch_test',Path(__file__).with_name('quantization_batch.py'))
                b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
        self.b=b; self.b.derive_params=lambda *args:self.p
        self.ck['validation_combined_mae_cp']=measures(self.rows,export.infer_fp32(self.x,self.p),1.2,-2,1500)['sargon_plus_nnue']['mae_cp']
        (self.run/'best.pt').write_bytes(b'best-checkpoint')
        (self.run/'epoch-000100.pt').write_bytes(b'completed checkpoint')
        (self.run/'prepared_dataset.pt').write_bytes(b'prepared')
        info=dict(format='picobit-residual-nnue-fp32-manifest-v1',**self.cfg,
                 validation_fen=[r['fen'] for r in self.rows],validation_ids=[r['id'] for r in self.rows],
                 validation_stockfish_white_cp=[r['sf_cp'] for r in self.rows],run_args={'batch':4,'epoch':100},
                 prepared_dataset='prepared_dataset.pt',
                 prepared_dataset_sha256=b.sha256(self.run/'prepared_dataset.pt'),data_sha256='data-test')
        (self.run/'manifest.json').write_text(json.dumps(info))
    def launch(self,*args):
        return self.b.main(['--run',str(self.run),*args])
    def test_extract_resume_compare_and_integrity(self):
        self.launch('--mon','2','--to','3')
        self.assertFalse((self.out/'comparison.json').exists())
        self.launch('--mon','4','--to','6')
        hashes={mode:self.b.sha256(self.out/mode/'weights.npz') for mode in MODES}
        self.launch('--mon','7')
        r=self.b.read_json(self.out/'comparison.json')
        self.assertEqual(r['validation_count'],12)
        self.assertEqual(r['validation_source'],'prepared_dataset')
        self.assertEqual([z['mode'] for z in r['results']],list(MODES))
        self.assertEqual(r['results'][0]['delta_mae_vs_exported_fp32_cp'],0.)
        self.assertEqual(r['results'][0]['quantization_drift_mae_cp'],0.)
        self.assertEqual(r['results'][-1]['weight_payload_bytes'],6792)
        self.assertEqual(r['original_validation_mae_cp'],r['recomputed_master_mae_cp'])
        with np.load(self.out/'bit'/'weights.npz',allow_pickle=False) as f:
            self.assertNotIn('w1',f.files)
            self.assertEqual(f['w1_packed'].dtype,np.uint8)
        self.launch('--mon','2') # idempotent extraction then fresh comparison
        self.assertEqual(hashes,{mode:self.b.sha256(self.out/mode/'weights.npz') for mode in MODES})
        (self.out/'int4'/'picoBit_residual.h').write_text('tampered')
        with self.assertRaisesRegex(RuntimeError,'modificado'):
            self.launch('--mon','7')
    def test_bad_source_and_baseline_rejected(self):
        self.launch('--mon','2','--to','6')
        (self.run/'best.pt').write_bytes(b'changed')
        with self.assertRaisesRegex(RuntimeError,'cambió'): self.launch('--mon','7')
        (self.run/'best.pt').write_bytes(b'best-checkpoint')
        self.b.predict_np=lambda model,x,device,batch:np.zeros(len(x),np.float32)
        with self.assertRaisesRegex(RuntimeError,'No se reproduce'): self.launch('--mon','7')
    def test_missing_final_checkpoint_does_not_block_best(self):
        (self.run/'epoch-000100.pt').unlink()
        (self.run/'epoch-000090.pt').write_bytes(b'earlier checkpoint')
        self.launch('--mon','2')
        report=self.b.read_json(self.out/'comparison.json')
        self.assertEqual(report['checkpoint_epoch'],21)
        self.assertEqual(report['training_checkpoint_observation']['planned_final_epoch'],100)
        self.assertEqual(report['training_checkpoint_observation']['latest_available_periodic_epoch'],90)
        self.assertFalse(report['training_checkpoint_observation']['final_checkpoint_present'])
        self.assertEqual(report['original_validation_mae_cp'],self.ck['validation_combined_mae_cp'])

    def test_periodic_files_not_required_and_plan_stable(self):
        self.launch('--mon','2','--to','2')
        plan_hash=self.b.sha256(self.out/'plan.json')
        (self.run/'epoch-000100.pt').unlink()
        self.launch('--mon','3')
        self.assertEqual(self.b.sha256(self.out/'plan.json'),plan_hash)
        self.assertFalse(self.b.read_json(self.out/'comparison.json')['training_checkpoint_observation']['final_checkpoint_present'])
    def test_dataset_hash_rejected(self):
        (self.run/'prepared_dataset.pt').write_bytes(b'corrupted')
        with self.assertRaisesRegex(ValueError,'SHA256'): self.launch('--mon','2','--to','2')


if __name__=='__main__': unittest.main()
