"""CPU-only regression tests for extension planning and trainer recovery (synthetic checkpoints)."""
import argparse
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time
import types
import unittest
from unittest.mock import patch

from kraken_extension import resolve_extensions, scheduled_lr, extension_for_epoch


def finished(n=10, lr=3e-5):
    return dict(history=[dict(epoch=i, lr=lr) for i in range(1,n+1)],
                complete=True, stop_reason='max_epochs')


class ExtensionPlanTests(unittest.TestCase):
    def test_original_schedule_exact(self):
        for epoch in range(1,11):
            for step in (0, 20, 99):
                expected=3e-5+(3e-4-3e-5)*.5*(1+math.cos(math.pi*((epoch-1)*100+step)/999))
                # Same expression ordering as the original trainer.
                actual=scheduled_lr(epoch,step,100,10,3e-4,3e-5)
                self.assertAlmostEqual(actual,expected,places=18)

    def test_new_segment_and_restart(self):
        state=finished()
        segments,target,new=resolve_extensions(state,10,15,1e-5)
        self.assertTrue(new); self.assertEqual(target,15); self.assertNotIn('extensions',state)
        plan=segments[0]
        self.assertEqual(scheduled_lr(11,0,100,10,3e-4,3e-5,plan),3e-5)
        self.assertEqual(scheduled_lr(15,99,100,10,3e-4,3e-5,plan),1e-5)
        rates=[scheduled_lr(e,j,100,10,3e-4,3e-5,plan) for e in range(11,16) for j in range(100)]
        self.assertTrue(all(a>=b for a,b in zip(rates,rates[1:])))
        state.update(extensions=segments,complete=False,stop_reason=None)
        self.assertEqual(resolve_extensions(state,10),(segments,15,False))
        self.assertEqual(resolve_extensions(state,10,15,1e-5),(segments,15,False))
        self.assertIsNone(extension_for_epoch(segments,10))
        self.assertEqual(extension_for_epoch(segments,11),plan)
        with self.assertRaises(ValueError): resolve_extensions(state,10,15,2e-5)
        with self.assertRaises(RuntimeError): resolve_extensions(state,10,20)

    def test_invalid_and_sequential_extensions(self):
        for state in (None,dict(finished(),complete=False),dict(finished(),stop_reason='patience')):
            with self.assertRaises(RuntimeError): resolve_extensions(state,10,15)
        with self.assertRaises(ValueError): resolve_extensions(finished(),10,9)
        with self.assertRaises(ValueError): resolve_extensions(finished(),10,15,4e-5)
        segments,*_=resolve_extensions(finished(),10,15)
        state=finished(15); state['history'][-1]['lr']=1e-5; state['extensions']=segments
        new,target,changed=resolve_extensions(state,10,20,3e-6)
        self.assertTrue(changed); self.assertEqual(target,20)
        self.assertEqual(new[-1]['start_lr'],1e-5)
        self.assertEqual(extension_for_epoch(new,15),segments[0])


class FakeOptimizer:
    def __init__(self,*args,**kwargs): self.state={'sentinel':42}
    def state_dict(self): return self.state
    def load_state_dict(self,state): self.state=dict(state)


class FakeModel:
    def parameters(self): return []
    def state_dict(self): return {'sentinel':99}


class TransactionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root=Path(self.tmp.name)
        self.ck=root/'checkpoints'; self.ck.mkdir()
        self.data=root/'data'; self.data.mkdir()
        self.statepath=self.data/'kraken_training.json'
        self.prep={'inputs':{'train':{'sha256':'train'},'val':{'sha256':'val'}},'tokens':{'train':1025,'val':1025}}
        common=types.ModuleType('kraken_common')
        common.__dict__.update(argparse=argparse,math=math,time=time,Path=Path,os=os,sys=sys,json=json,
                               DATA=self.data,CK=self.ck,ASSETS=root,parser=lambda desc:argparse.ArgumentParser(description=desc),
                               plan=lambda a:{'test':True},ensure_dirs=lambda:None,
                               original_assets=lambda:(root/'original.pt',None,None),
                               require_stage=lambda name,p:self.prep)
        backend=types.ModuleType('backend')
        backend.__dict__.update(EXPECTED_CONFIG={'small':True},UPSTREAM=root,WEIGHTS_SHA='original',
                                META_SHA='meta',MODEL_BLOB='blob',REVISION='rev',device_for=lambda d:d,sync=lambda d:None)
        torch=types.ModuleType('torch')
        torch.optim=types.SimpleNamespace(AdamW=FakeOptimizer)
        with patch.dict(sys.modules,{'kraken_common':common,'backend':backend,'numpy':types.ModuleType('numpy'),'torch':torch}):
            spec=importlib.util.spec_from_file_location('train_test_stub',Path(__file__).with_name('train.py'))
            t=importlib.util.module_from_spec(spec); spec.loader.exec_module(t)
        self.t=t
        def save_json(p,obj):
            p=Path(p); tmp=p.with_suffix(p.suffix+'.part'); tmp.write_text(json.dumps(obj)); os.replace(tmp,p)
        def metadata(p):
            p=Path(p); b=p.read_bytes(); return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
        def check_meta(m):
            if m['sha256'] in ('train','val'): return m['sha256']
            p=Path(m['path'])
            if metadata(p)!=m: raise RuntimeError('bad checkpoint')
            return p
        def save_pt(p,obj): save_json(p,obj); return metadata(p)
        t.atomic_json=save_json; t.read_json=lambda p:json.loads(Path(p).read_text())
        t.metadata=metadata; t.digest=lambda p:metadata(p)['sha256']; t.check_meta=check_meta
        t.save_pt=save_pt; t.atomic_copy=shutil.copyfile
        t.load_model=lambda p,d:(FakeModel(),t.read_json(p))
        t.assert_finite=lambda *a:None; t.rng_state=lambda d:{'sentinel':7}
        t.restore_rng=lambda s,d:self.assertEqual(s,{'sentinel':7})
        t.TokenBlocks=lambda p,n:types.SimpleNamespace(blocks=8,n=1024)
        t.stage_manifest=lambda name,p,inputs,extra:save_json(self.data/(name+'.json'),dict(inputs=inputs,**extra))
        a=t.add_train_args(argparse.ArgumentParser()).parse_args(['--batch','1','--grad-accum','1','--device','cpu'])
        self.cfg=t.config(a,self.prep)
        history=[dict(epoch=i,lr=3e-5,validate_loss=.5-i*.01) for i in range(1,11)]
        self.initial=save_pt(self.ck/'epoch-010.pt',dict(model={'sentinel':99},optimizer={'sentinel':42},rng={'sentinel':7},
                                                 epoch=10,kraken_config=self.cfg))
        shutil.copyfile(self.ck/'epoch-010.pt',self.ck/'best.pt')
        save_json(self.statepath,dict(config=self.cfg,history=history,best_epoch=10,best_loss=.4,
                                    stale_epochs=0,latest=self.initial,complete=True,stop_reason='max_epochs'))
        self.interrupt=True; self.resumed=False
        def fake_train(model,ds,opt,a,device,epoch,resume=None,checkpoint=None,extension=None):
            self.assertEqual(opt.state,{'sentinel':42})
            if self.interrupt:
                self.interrupt=False
                checkpoint(dict(phase='train',next_step=3,done=384,loss_sum=100.,lr=scheduled_lr(epoch,2,8,a.epochs,a.lr,a.min_lr,extension)))
                raise KeyboardInterrupt
            if epoch==11:
                self.assertEqual(resume['next_step'],3); self.resumed=True
            lr=scheduled_lr(epoch,7,8,a.epochs,a.lr,a.min_lr,extension)
            checkpoint(dict(phase='verify',next_step=8,done=1024,loss_sum=200.,lr=lr))
            return 200./1024,lr
        t.train_epoch=fake_train
        t.evaluate=lambda model,ds,batch,device,dtype,label: .4-(int(label.split()[1].split('/')[0])-10)*.001
    def run_main(self,*args):
        with patch.object(sys,'argv',['train.py','--batch','1','--grad-accum','1','--device','cpu',*args]):
            self.t.main()
    def test_interrupt_resume_and_complete(self):
        with self.assertRaises(KeyboardInterrupt): self.run_main('--extend','15','--extend-min-lr','1e-5')
        state=self.t.read_json(self.statepath)
        self.assertFalse(state['complete']); self.assertEqual(len(state['history']),10)
        self.assertTrue((self.data/'kraken_training.pre-extension-010.json').is_file())
        self.assertEqual(self.t.metadata(self.ck/'epoch-010.pt'),self.initial)
        self.run_main()
        state=self.t.read_json(self.statepath)
        self.assertTrue(self.resumed); self.assertEqual(len(state['history']),15)
        self.assertTrue(state['complete']); self.assertEqual(state['best_epoch'],15)
        self.assertEqual(state['history'][-1]['lr'],1e-5)
        self.assertEqual(state['config'],self.cfg)
        self.assertEqual(self.t.metadata(self.ck/'epoch-010.pt'),self.initial)
        self.assertEqual(self.t.read_json(self.ck/'best.pt')['epoch'],15)
        self.assertEqual(self.t.read_json(self.data/'kraken_train.json')['target_epochs'],15)
        self.run_main('--extend','15') # completed, idempotent; no training
        self.assertEqual(len(self.t.read_json(self.statepath)['history']),15)


    def test_early_stop_preserves_original_best(self):
        def no_interrupt(model,ds,opt,a,device,epoch,resume=None,checkpoint=None,extension=None):
            lr=scheduled_lr(epoch,7,8,a.epochs,a.lr,a.min_lr,extension)
            checkpoint(dict(phase='verify',next_step=8,done=1024,loss_sum=250.,lr=lr))
            return 250./1024,lr
        self.t.train_epoch=no_interrupt
        self.t.evaluate=lambda *args: .41
        self.run_main('--extend','15')
        state=self.t.read_json(self.statepath)
        self.assertEqual(len(state['history']),12)
        self.assertEqual(state['stop_reason'],'patience')
        self.assertEqual(state['best_epoch'],10)
        self.assertEqual(self.t.read_json(self.ck/'best.pt')['epoch'],10)
        self.assertEqual(self.t.metadata(self.ck/'epoch-010.pt'),self.initial)
        self.run_main()
        self.assertEqual(len(self.t.read_json(self.statepath)['history']),12)


if __name__=='__main__': unittest.main()
