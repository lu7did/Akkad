"""picoBit integration regression; no real weights, GPU or trainer needed."""
from pathlib import Path
import hashlib
import importlib.util
import json
import sys
import tempfile
import types
import unittest
from unittest.mock import patch

import numpy as np

NURSE = Path(__file__).resolve().parents[1]
ROOT = NURSE.parent
sys.path.insert(0, str(NURSE/'src'))
from nurse.picobit_eval import MODES, PicoBitEvaluator


def import_file(name, path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class PicoBitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.quant=import_file('picobit_export_quantization',ROOT/'picoBit'/'tools'/'train'/'quantization.py')
        cls.configurator=import_file('picobit_configurator',NURSE/'tools'/'configure_picobit_brains.py')

    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.run=Path(self.tmp.name)/'run'
        self.root=self.run/'quantization'; self.root.mkdir(parents=True)
        self.epoch=21
        rng=np.random.default_rng(71)
        self.p=dict(w1=rng.normal(0,.07,(64,781)).astype(np.float32),
                    w2=rng.normal(0,.15,(64,64)).astype(np.float32),
                    outw=rng.normal(0,20,64).astype(np.float32),
                    b1=rng.normal(.2,.08,64).astype(np.float32),
                    b2=rng.normal(.2,.08,64).astype(np.float32),
                    outbias=2.5,alpha=2.1,beta=-4.,clip=1500.)
        self.x=np.zeros((14,781),np.float32); self.x[1]=1
        for row in self.x[2:]: row[rng.choice(781,32,replace=False)]=1
        manifest=self.run/'manifest.json'
        manifest.write_text(json.dumps({'sargon_sha256':sha(NURSE/'src'/'nurse'/'_picobit_sargon.py')}))
        self.plan=self.root/'plan.json'
        self.plan.write_text(json.dumps(dict(schema='picobit-quantization-batch-v1',modes=list(MODES),
                                             manifest_sha256=sha(manifest))))
        self.paths={}; self.q={}
        for mode in MODES:
            d=self.root/mode; d.mkdir(); path=d/'weights.npz'
            q=None if mode=='fp32' else self.quant.quantize_params(self.p,mode)
            arrays={k:np.asarray(self.p[k],np.float32) for k in ('b1','b2','outbias')}
            arrays.update({k:np.asarray(self.p[k],np.float64) for k in ('alpha','beta','clip')})
            if q is None: arrays.update({k:self.p[k] for k in ('w1','w2','outw')})
            else:
                for name,z in q['layers'].items():
                    arrays[name+'_packed']=z['packed']; arrays[name+'_scale']=z['scale']
            np.savez(path,**arrays)
            (d/'candidate.json').write_text(json.dumps(dict(version=1,mode=mode,payload_sha256=sha(path),
                    plan_sha256=sha(self.plan))))
            self.paths[mode]=path; self.q[mode]=q

    def test_all_modes_match_training_export(self):
        for mode in MODES:
            with self.subTest(mode=mode):
                ev=PicoBitEvaluator(self.paths[mode])
                self.assertEqual(ev.mode,mode); self.assertEqual(ev.plan_sha256,sha(self.plan))
                if mode=='fp32':
                    h1=np.clip(self.x@self.p['w1'].T+self.p['b1'],0,1)
                    h2=np.clip(h1@self.p['w2'].T+self.p['b2'],0,1)
                    ref=h2@self.p['outw']+np.float32(self.p['outbias'])
                else:
                    ref=self.quant.infer_quantized(self.x,self.p,self.q[mode])
                got=np.array([ev.residual(x) for x in self.x])
                np.testing.assert_allclose(got,ref,rtol=0,atol=.002)
                ev.close()

    def test_fen_features_calibration_and_white_perspective(self):
        class Board:
            turn=False; ep_square=20
            def piece_map(self):
                return {0:types.SimpleNamespace(color=True,piece_type=4),
                        63:types.SimpleNamespace(color=False,piece_type=4)}
            def has_kingside_castling_rights(self,c): return c
            def has_queenside_castling_rights(self,c): return not c
        ev=PicoBitEvaluator(self.paths['int4'])
        board=Board(); x=ev.features(board)
        self.assertEqual(set(np.flatnonzero(x)),{3*64,9*64+63,769,772,777})
        module=types.ModuleType('nurse._picobit_sargon')
        # The real kernel is tested on actual chess positions when python-chess
        # is installed. Here isolate the formula and score perspective.
        module.evaluate_sargon=lambda b:100000
        with patch.dict(sys.modules,{'nurse._picobit_sargon':module}):
            self.assertEqual(ev.evaluate(board),round(ev.clip+ev.residual(x)))
            module.evaluate_sargon=lambda b:-30
            self.assertEqual(ev.evaluate(board),round(ev.alpha*(-30)+ev.beta+ev.residual(x)))

    def test_candidate_hash_and_manifest_validation(self):
        path=self.paths['bit']
        candidate=path.parent/'candidate.json'
        m=json.loads(candidate.read_text()); m['payload_sha256']='0'*64
        candidate.write_text(json.dumps(m))
        with self.assertRaisesRegex(ValueError,'candidate.json'):
            PicoBitEvaluator(path)
        # Standalone valid weights remain usable without original training data.
        candidate.unlink()
        self.assertEqual(PicoBitEvaluator(path).mode,'bit')
        self.assertIsNone(PicoBitEvaluator(path).plan_sha256)
        (self.run/'manifest.json').write_text('{}')
        with self.assertRaisesRegex(ValueError,'manifest changed'):
            PicoBitEvaluator(self.paths['fp32'])

    def test_profiles_and_registry(self):
        from nurse.engine_registry import entry,ensure_pair,factory
        from nurse.config import read_brain
        profiles=self.configurator.build_brains(self.run)
        self.assertEqual(list(profiles),[f'picobit-{m}' for m in MODES])
        self.assertEqual({p['player'] for p in profiles.values()},{'sargon-plus'})
        self.assertEqual({(p['Depth'],p['QDepth'],p['tmax'],p['timeout']) for p in profiles.values()},{(2,2,15000,30000)})
        config=self.run/'brains.json'
        existing={'schema_version':1,'brains':{'keep':{'type':'external','url':'localhost:6000'}}}
        config.write_text(json.dumps(existing))
        self.assertTrue(self.configurator.atomic_update(config,profiles))
        self.assertFalse(self.configurator.atomic_update(config,profiles))
        self.assertEqual(json.loads(config.read_text())['brains']['keep'],existing['brains']['keep'])
        ensure_pair('sargon-plus','picoBit',nurse_only=True)
        self.assertEqual(entry('evaluator','picoBit')['id'],'picobit')
        plugin=factory('evaluator','picoBit')
        for mode in MODES:
            cfg=read_brain(config,'picobit-'+mode)
            self.assertEqual(cfg['_player'],'sargon-plus'); self.assertEqual(cfg['_evaluator'],'picobit')
            self.assertEqual(plugin(network=cfg['_network']).mode,mode)

    def test_real_board_against_source_kernel(self):
        try: import chess
        except ImportError: self.skipTest('python-chess not installed')
        original=import_file('picobit_train_sargon',ROOT/'picoBit'/'tools'/'train'/'sargon.py')
        board=chess.Board(); board.push_san('e4')
        for mode in MODES:
            ev=PicoBitEvaluator(self.paths[mode])
            x=ev.features(board)
            self.assertEqual(x[768],0)
            self.assertEqual(x[769:773].sum(),4)
            self.assertEqual(x[773+4],1)
            score=np.clip(ev.alpha*original.evaluate_sargon(board)+ev.beta,-ev.clip,ev.clip)+ev.residual(x)
            self.assertEqual(ev.evaluate(board),round(float(score)))


if __name__=='__main__': unittest.main()
