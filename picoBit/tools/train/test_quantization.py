"""Regression tests: numpy + native C compiler. No checkpoint, GPU or chess required."""
import ctypes
import importlib.util
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import types
import unittest
from unittest.mock import patch
import numpy as np

from quantization import (MODES, quantize_layer, unpack_layer, quantize_params,
                          infer_quantized, storage_info, generate_quantized_header)


def params(seed=46):
    rng=np.random.default_rng(seed)
    return dict(w1=rng.normal(0,.07,(64,781)).astype(np.float32),
                w2=rng.normal(0,.15,(64,64)).astype(np.float32),
                outw=rng.normal(0,23,64).astype(np.float32),
                b1=rng.normal(.2,.08,64).astype(np.float32),
                b2=rng.normal(.2,.08,64).astype(np.float32),
                outbias=2.5,alpha=1.2,beta=-2.,clip=1500.)


def load_export():
    fake_train=types.ModuleType('train')
    fake_train.__dict__.update(INPUT_DIM=781,VERSION='test',checkpoint_read=None,
        fen_to_features=None,predict_np=None,measures=None,evaluate_sargon=None)
    with patch.dict(sys.modules,{'train':fake_train,'chess':types.ModuleType('chess')}):
        spec=importlib.util.spec_from_file_location('export_test_stub',Path(__file__).with_name('export.py'))
        module=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return module


class PackingTests(unittest.TestCase):
    def test_odd_width_signed_roundtrip(self):
        w=np.array([[-7.,-6.,-2.,0.,3.,7.,-1.],[0,0,0,0,0,0,0]],dtype=np.float32)
        for mode in MODES[1:]:
            with self.subTest(mode=mode):
                z=quantize_layer(w,mode)
                decoded=unpack_layer(z['packed'],7,mode)
                np.testing.assert_array_equal(decoded,z['q'])
                self.assertTrue(np.all(decoded[1]*z['scale'][1]==0))
                if mode=='int4':
                    self.assertEqual(z['packed'].shape,(2,4))
                    np.testing.assert_array_equal(decoded[0],w[0])
                    self.assertEqual(int(z['packed'][0,0]),0xA9)
                if mode=='bit':
                    self.assertEqual(z['packed'].shape,(2,1))
                    self.assertEqual(set(decoded.flatten()),{-1,1})

    def test_exact_storage(self):
        p=params()
        sizes={'fp32':216576,'int16':108288,'int8':54144,'int4':27104,'bit':6792}
        for mode in MODES:
            q=None if mode=='fp32' else quantize_params(p,mode)
            r=storage_info(p,q)
            self.assertEqual(r['weight_payload_bytes'],sizes[mode])
            self.assertEqual(r['total_parameter_bytes'],sizes[mode]+516+24+(0 if q is None else 516))
    def test_reject_nonfinite(self):
        with self.assertRaises(ValueError): quantize_layer([[1.,np.nan]],'bit')
        with self.assertRaises(ValueError): quantize_layer([[np.inf]],'int4')


class NativeTests(unittest.TestCase):
    def test_c_and_cpp_export_and_incremental_agreement(self):
        if not shutil.which('gcc') or not shutil.which('g++'):
            self.skipTest('GCC/G++ not installed')
        export=load_export()
        p=params(); rng=np.random.default_rng(60)
        x=np.zeros((15,781),np.float32)
        x[1]=1 # exercise largest possible accumulator
        for row in x[2:]: row[rng.choice(781,size=32,replace=False)]=1
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for mode in MODES:
                with self.subTest(mode=mode):
                    q=None if mode=='fp32' else quantize_params(p,mode)
                    header=export.generate_header(p) if q is None else generate_quantized_header(p,q)
                    expected=export.infer_fp32(x,p) if q is None else infer_quantized(x,p,q)
                    (root/'model.h').write_text(header)
                    wrapper=r'''
#include "model.h"
#ifdef __cplusplus
extern "C" {
#endif
float evaluate(const uint16_t *features,size_t n){
    pb_acc_t acc[PB_HIDDEN]; pb_fc1_init(acc,features,n);
    return pb_residual_from_acc(acc);
}
float delta_eval(const uint16_t *features,size_t n,uint16_t removed,uint16_t added){
    pb_acc_t acc[PB_HIDDEN]; pb_fc1_init(acc,features,n);
    pb_fc1_delta(acc,removed,-1); pb_fc1_delta(acc,added,1);
    return pb_residual_from_acc(acc);
}
#ifdef __cplusplus
}
#endif
'''
                    for language,compiler,std,ext in [('C','gcc','c99','c'),('C++','g++','c++11','cpp')]:
                        file=root/f'wrapper.{ext}'; file.write_text(wrapper)
                        dll=root/f'{mode}-{ext}.so'
                        subprocess.run([compiler,'-std='+std,'-O2','-ffp-contract=off','-Wall','-Wextra','-Werror',
                                        '-shared','-fPIC',str(file),'-o',str(dll)],check=True,capture_output=True)
                        lib=ctypes.CDLL(str(dll)); ptr=ctypes.POINTER(ctypes.c_uint16)
                        lib.evaluate.argtypes=[ptr,ctypes.c_size_t]; lib.evaluate.restype=ctypes.c_float
                        lib.delta_eval.argtypes=[ptr,ctypes.c_size_t,ctypes.c_uint16,ctypes.c_uint16]
                        lib.delta_eval.restype=ctypes.c_float
                        for i,row in enumerate(x):
                            active=np.flatnonzero(row).astype(np.uint16)
                            got=lib.evaluate(active.ctypes.data_as(ptr),len(active))
                            self.assertAlmostEqual(got,float(expected[i]),delta=.002,msg=(mode,language,i))
                        row=x[2].copy(); active=np.flatnonzero(row).astype(np.uint16)
                        removed=int(active[0]); added=int(np.flatnonzero(row==0)[0])
                        row[removed]=0; row[added]=1
                        exp=export.infer_fp32(row,p) if q is None else infer_quantized(row,p,q)
                        got=lib.delta_eval(active.ctypes.data_as(ptr),len(active),removed,added)
                        self.assertAlmostEqual(got,float(exp[0]),delta=.002,msg=(mode,language,'delta'))


class ExportTests(unittest.TestCase):
    def test_rejection_override_and_preservation(self):
        export=load_export(); p=params()
        export.checkpoint_read=lambda path:(None,{'epoch':21,'validation_combined_mae_cp':132.89})
        export.derive_params=lambda *a:p
        export.predict_np=lambda model,x,device,batch:export.infer_fp32(x,p)
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); source=root/'best.pt'; source.write_bytes(b'synthetic checkpoint')
            target=root/'test_bit.h'; target.write_text('existing header')
            args=['--in',str(source),'--out',str(target),'--quant','BIT','--check-count','9','--max-export-error-cp','0.001']
            with self.assertRaises(RuntimeError): export.main(args)
            self.assertEqual(target.read_text(),'existing header')
            report=json.loads(target.with_suffix('.export.json').read_text())
            self.assertEqual(report['status'],'rejected'); self.assertFalse(report['header_written'])
            self.assertEqual(report['storage']['weight_payload_bytes'],6792)
            self.assertEqual(export.main(args+['--allow-excess-error']),0)
            self.assertIn('EXPERIMENTAL',target.read_text())
            report=json.loads(target.with_suffix('.export.json').read_text())
            self.assertTrue(report['header_written']); self.assertEqual(report['status'],'experimental')
            self.assertEqual(report['header_sha256'],export.sha256(target))
            self.assertEqual(source.read_bytes(),b'synthetic checkpoint')
            target=root/'fp32.h'
            self.assertEqual(export.main(['--in',str(source),'--out',str(target)]),0)
            self.assertEqual(json.loads(target.with_suffix('.export.json').read_text())['mode'],'fp32')


    def test_full_manifest_and_stockfish_metrics(self):
        export=load_export(); p=params()
        config=dict(sargon_sha256='sargon-test',alpha=1.2,beta=-2.,clip_cp=1500.,input_dim=781,hidden=64)
        export.checkpoint_read=lambda path:(None,{'epoch':21,'config':config,'validation_combined_mae_cp':132.89})
        export.derive_params=lambda *a:p
        export.predict_np=lambda model,x,device,batch:export.infer_fp32(x,p)
        export.chess.Board=lambda fen:int(fen)
        export.fen_to_features=lambda board:np.eye(1,781,k=board,dtype=np.float32)[0]
        export.evaluate_sargon=lambda board:float(board*20)
        def measures(rows,pred,alpha,beta,clip):
            sf=np.asarray([r['sf_cp'] for r in rows]); sc=np.asarray([r['sargon'] for r in rows])*alpha+beta
            return {'sargon_cal':{'mae_cp':float(np.abs(sc-sf).mean())},
                    'sargon_plus_nnue':{'mae_cp':float(np.abs(sc+pred-sf).mean())}}
        export.measures=measures
        real_sha=export.sha256
        export.sha256=lambda path:'sargon-test' if Path(path).name=='sargon.py' else real_sha(path)
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); source=root/'best.pt'; source.write_bytes(b'test')
            manifest=root/'manifest.json'
            manifest.write_text(json.dumps(dict(format='picobit-residual-nnue-fp32-manifest-v1',**config,
                     validation_fen=['1','2','3','4'],validation_stockfish_white_cp=[10.,20.,30.,40.])))
            target=root/'int4.h'
            self.assertEqual(export.main(['--in',str(source),'--manifest',str(manifest),'--out',str(target),
                '--quant','int4','--check-count','0','--allow-excess-error']),0)
            report=json.loads(target.with_suffix('.export.json').read_text())
            self.assertEqual(report['checked'],4)
            self.assertEqual(report['validation_source'],'held_out_manifest')
            self.assertIn('delta_mae_cp',report['stockfish_validation'])


if __name__=='__main__': unittest.main()
