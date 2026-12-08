"""CPU-only regression tests for Kraken recovery; no real datasets or weights."""
import tempfile, unittest, contextlib, io, copy, sys, math, json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import numpy as np
import torch
import train

class Toy(torch.nn.Module):
    def __init__(self):
        super().__init__(); self.e=torch.nn.Embedding(8,8); self.drop=torch.nn.Dropout(.2); self.fc=torch.nn.Linear(8,8)
    def forward(self,x,targets):
        logits=self.fc(self.drop(self.e(x)))
        return logits,torch.nn.functional.cross_entropy(logits.reshape(-1,8),targets.reshape(-1),ignore_index=-1)

class StopTest(Exception): pass

class RecoveryTests(unittest.TestCase):
    def setUp(self):
        torch.set_num_threads(1); self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name)
        self.out=contextlib.redirect_stdout(io.StringIO()); self.out.__enter__()
        self.patches=[patch.object(train,'DATA',self.root),patch.object(train,'CK',self.root)]
        for p in self.patches: p.start()
        f=self.root/'tokens.bin'; (np.arange(1300,dtype=np.uint16)%8).astype('<u2').tofile(f)
        self.ds=train.TokenBlocks(f,1300); self.a=SimpleNamespace(seed=42,batch=2,grad_accum=2,epochs=3,min_lr=.001,lr=.01,dtype='fp32',clip=1.)
    def tearDown(self):
        for p in reversed(self.patches): p.stop()
        self.out.__exit__(None,None,None); self.tmp.cleanup()
    def load(self,path,device):
        ck=torch.load(path,map_location='cpu',weights_only=True); m=Toy(); m.load_state_dict(ck['model']); return m,ck
    def test_resume_exact_optimizer_and_rng(self):
        torch.manual_seed(7); m=Toy(); initial=copy.deepcopy(m.state_dict()); rng=train.rng_state('cpu')
        opt=torch.optim.AdamW(m.parameters(),lr=.01)
        expected=train.train_epoch(m,self.ds,opt,self.a,'cpu',2)
        target=copy.deepcopy(m.state_dict()); opt_target=copy.deepcopy(opt.state_dict())
        other=Toy(); other.load_state_dict(initial); op=torch.optim.AdamW(other.parameters(),lr=.01); train.restore_rng(rng,'cpu')
        r=train.Recovery({'run':1},2,'parent',self.ds,self.a)
        def save_and_stop(c):
            r.save(other,op,'cpu',c); raise StopTest
        with self.assertRaises(StopTest): train.train_epoch(other,self.ds,op,self.a,'cpu',2,checkpoint=save_and_stop,interval=0)
        r2=train.Recovery({'run':1},2,'parent',self.ds,self.a)
        with patch.object(train,'load_model',side_effect=self.load): resumed,ck,cursor=r2.load('cpu')
        op2=torch.optim.AdamW(resumed.parameters(),lr=.01); op2.load_state_dict(ck['optimizer']); train.restore_rng(ck['rng'],'cpu')
        actual=train.train_epoch(resumed,self.ds,op2,self.a,'cpu',2,resume=cursor,checkpoint=lambda c:r2.save(resumed,op2,'cpu',c),interval=0)
        self.assertEqual(actual,expected)
        for k,v in resumed.state_dict().items(): self.assertTrue(torch.equal(v,target[k]),k)
        for k,state in op2.state_dict()['state'].items():
            for name,v in state.items(): self.assertTrue(torch.equal(v,opt_target['state'][k][name]),name)
        with patch.object(train,'load_model',side_effect=self.load): _,_,last=r2.load('cpu')
        self.assertEqual(last['phase'],'verify'); self.assertEqual(last['done'],self.ds.n)
    def test_corrupt_latest_uses_other_slot(self):
        m=Toy(); op=torch.optim.AdamW(m.parameters()); r=train.Recovery({'run':1},2,'parent',self.ds,self.a)
        train.train_epoch(m,self.ds,op,self.a,'cpu',2,checkpoint=lambda c:r.save(m,op,'cpu',c),interval=0)
        latest=r.path(r.slot); latest.write_bytes(b'corrupt')
        other=train.Recovery({'run':1},2,'parent',self.ds,self.a)
        with patch.object(train,'load_model',side_effect=self.load): _,_,c=other.load('cpu')
        self.assertLess(c['next_step'],3); self.assertEqual(c['phase'],'train')
    def test_nonfinite_does_not_replace_good_slot(self):
        m=Toy(); op=torch.optim.AdamW(m.parameters()); r=train.Recovery({'run':1},2,'parent',self.ds,self.a)
        train.train_epoch(m,self.ds,op,self.a,'cpu',2,checkpoint=lambda c:r.save(m,op,'cpu',c),interval=0)
        manifest=train.read_json(r.manifest(r.slot)); sha=train.digest(r.path(r.slot))
        with torch.no_grad(): next(m.parameters()).fill_(float('nan'))
        with self.assertRaises(RuntimeError): r.save(m,op,'cpu',manifest['cursor'])
        self.assertEqual(train.digest(r.path(r.slot)),sha)
    def test_fp32_retry_counts_batch_once(self):
        class Fallback(Toy):
            def forward(self,x,targets):
                if torch.is_autocast_enabled('cpu'): return None,torch.tensor(float('nan'))
                return None,torch.tensor(.25)
        actual=train.evaluate(Fallback(),self.ds,2,'cpu','bf16','verify')
        self.assertEqual(actual,.25)
        rows=[json.loads(line) for line in (self.root/'kraken_numeric_errors.jsonl').read_text().splitlines()]
        self.assertTrue(any(x['fp32_loss']=='0.25' for x in rows)); self.assertEqual(rows[0]['token_offset'],0)
    def test_fp32_failure_stops(self):
        class Bad(Toy):
            def forward(self,x,targets): return None,torch.tensor(float('nan'))
        with self.assertRaisesRegex(RuntimeError,'BF16 and FP32'): train.evaluate(Bad(),self.ds,2,'cpu','bf16','verify')
        self.assertTrue((self.root/'kraken_numeric_errors.jsonl').exists())
    def test_main_resumes_old_epoch_and_pending_verify(self):
        # Exercise main with an original-format epoch-001 checkpoint and manifest.
        cfg={'test':1}; original=self.root/'original.pt'; m=Toy(); params=list(m.parameters()); opt=torch.optim.AdamW([{'params':[x for x in params if x.dim()>=2],'weight_decay':.1},{'params':[x for x in params if x.dim()<2],'weight_decay':0.}],lr=.0003,betas=(.9,.95),fused=False,foreach=False)
        old=self.root/'epoch-001.pt'; torch.save({'model':m.state_dict(),'optimizer':opt.state_dict(),'rng':train.rng_state('cpu'),'epoch':1,'kraken_config':cfg},old)
        best=self.root/'best.pt'; best.write_bytes(old.read_bytes()); oldsha=train.digest(old)
        history=[{'epoch':1}]; state={'config':cfg,'history':history,'best_epoch':1,'best_loss':.1,'stale_epochs':0,'latest':train.metadata(old),'complete':False,'stop_reason':None}
        train.atomic_json(self.root/'kraken_training.json',state)
        token=train.metadata(self.root/'tokens.bin'); prep={'inputs':{'train':token,'val':token},'tokens':{'train':1300,'val':1300}}
        argv=['train.py','--device','cpu','--dtype','fp32','--epochs','2','--batch','2','--grad-accum','2']
        with contextlib.ExitStack() as stack:
            for name,value in {'ensure_dirs':lambda:None,'original_assets':lambda:(original,None,None),'device_for':lambda d:d,'require_stage':lambda *a:prep,'config':lambda *a:cfg,'load_model':self.load,'stage_manifest':lambda *a:None}.items(): stack.enter_context(patch.object(train,name,side_effect=value))
            stack.enter_context(patch.object(sys,'argv',argv))
            with patch.object(train,'evaluate',side_effect=RuntimeError('simulated verify failure')):
                with self.assertRaisesRegex(RuntimeError,'simulated verify failure'): train.main()
            self.assertEqual(train.digest(old),oldsha); self.assertEqual(train.digest(best),oldsha)
            self.assertEqual(train.read_json(self.root/'kraken_training.json')['history'],history)
            with patch.object(train,'train_epoch',side_effect=AssertionError('must not train twice')),patch.object(train,'evaluate',side_effect=[.2,.3]): train.main()
            self.assertEqual(train.digest(old),oldsha); self.assertEqual(train.digest(best),oldsha)
            self.assertEqual(train.read_json(self.root/'kraken_training.json')['history'][-1]['epoch'],2)
            self.assertTrue((self.root/'epoch-002.pt').exists())

if __name__=='__main__': unittest.main()
