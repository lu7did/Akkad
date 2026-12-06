"""Offline tests of Kraken components, no real weights/datasets, no Stockfish/Rust/XPU."""
import contextlib, io, tempfile, unittest, struct, sys, json, math
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import numpy as np
import torch
import kraken_common as c
import chimera_convert, binpack_convert, download_common, consolidate, prepare, train

class Toy(torch.nn.Module):
    def __init__(self):
        super().__init__(); self.e=torch.nn.Embedding(58,8); self.fc=torch.nn.Linear(8,58)
    def forward(self,x,targets):
        logits=self.fc(self.e(x)); return logits,torch.nn.functional.cross_entropy(logits.reshape(-1,58),targets.reshape(-1),ignore_index=-1)

class Tests(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory(); self.root=Path(self.t.name); self.output=contextlib.redirect_stdout(io.StringIO()); self.output.__enter__()
    def tearDown(self): self.output.__exit__(None,None,None); self.t.cleanup()
    def test_default_quotas(self):
        self.assertEqual(c.quotas(10_000_000,.7,.2),{'chimera':{'train':2400000,'val':600000,'total':3000000},'binpack':{'train':5600000,'val':1400000,'total':7000000},'total':10000000,'train':8000000,'val':2000000})
    def test_invalid_quotas(self):
        for args in ((1,.7,.2),(10,1,.2),(10,.7,0),(10,float('nan'),.2)):
            with self.assertRaises(ValueError): c.quotas(*args)
    def test_rounding(self):
        q=c.quotas(101,.7,.2); self.assertEqual(q['total'],101); self.assertEqual(q['train']+q['val'],101); self.assertEqual(q['chimera']['total']+q['binpack']['total'],101)
    def test_original_composition(self):
        v=chimera_convert.source_counts(3000000); self.assertEqual(sum(v.values()),3000000); self.assertGreater(v['beaver'],10000)
    def test_blocks_and_truncated(self):
        r=dict(fen='8/8/8/8/8/8/PP6/K6k w - - 0 1',uci='a2a3',san='a3'); p=self.root/'source.txt'; p.write_text(c.text_record(r)*2,encoding='utf-8')
        self.assertEqual([x[1] for x in chimera_convert.blocks(p)],[r,r]); p.write_text('<|position-start|>\n',encoding='utf-8')
        with self.assertRaises(ValueError): list(chimera_convert.blocks(p))
    def test_chunk_index(self):
        p=self.root/'tiny.binpack'; p.write_bytes(b'BINP'+struct.pack('<I',3)+b'abc'+b'BINP'+struct.pack('<I',2)+b'xy'); self.assertEqual(binpack_convert.chunk_offsets(p),[0,11]); p.write_bytes(p.read_bytes()[:-1])
        with self.assertRaises(ValueError): binpack_convert.chunk_offsets(p)
    def test_sqlite_dedup_and_export(self):
        db=c.open_db(self.root/'test.sqlite'); self.assertEqual(c.insert(db,'position1',{'source':'woodpecker','uci':'a2a3'},42),1); self.assertEqual(c.insert(db,'position1',{'source':'binpack','uci':'b2b3'},42),0); self.assertEqual(c.insert(db,'position2',{'source':'woodpecker','uci':'a2a4'},42),1); db.commit()
        p=self.root/'out.jsonl'; c.export(db,[],42,p,{'woodpecker':2}); self.assertEqual(len(list(c.records(p))),2); db.close()
    def test_http_download_checksum_and_cache(self):
        class Response(io.BytesIO): headers={'Content-Length':'3'}
        p=self.root/'file'; sha=c.hashlib.sha256(b'abc').hexdigest()
        with patch.object(download_common,'request',side_effect=lambda *a,**k:Response(b'abc')) as req:
            m=download_common.download('https://example.invalid/file',p,sha=sha,size=3); self.assertEqual(m['sha256'],sha); download_common.download('https://example.invalid/file',p,sha=sha,size=3); self.assertEqual(req.call_count,1)
        p.write_bytes(b'bad')
        with self.assertRaises(RuntimeError): download_common.download('https://example.invalid/file',p,sha=sha,size=3)
    def test_download_reject_bad(self):
        class Response(io.BytesIO): headers={'Content-Length':'3'}
        p=self.root/'file'; sha=c.hashlib.sha256(b'abc').hexdigest()
        with patch.object(download_common,'request',return_value=Response(b'bad')), self.assertRaises(RuntimeError): download_common.download('https://example.invalid/file',p,sha=sha,size=3)
        self.assertFalse(p.exists())
    def test_consolidate_and_prepare(self):
        n=20; a=SimpleNamespace(positions=n,new_fraction=.7,val_fraction=.2,seed=42); p=c.plan(a); q=p['quotas']; r=dict(fen='8/8/8/8/8/8/PP6/K6k w - - 0 1',uci='a2a3',san='a3',score=None); charset=sorted(set(c.text_record(r))); stoi={x:i for i,x in enumerate(charset)}
        with patch.object(c,'DATA',self.root),patch.object(consolidate,'DATA',self.root),patch.object(prepare,'DATA',self.root),patch.object(consolidate,'ensure_dirs'),patch.object(prepare,'original_assets',return_value=(None,self.root/'meta.pkl',stoi)):
            (self.root/'meta.pkl').write_bytes(b'meta'); inp={}
            for name,kind,stage,key in [('chimera','woodpecker','kraken_chimera_convert','original'),('binpack','binpack','kraken_binpack_convert','binpack')]:
                f=self.root/(name+'.jsonl'); f.write_text(''.join(json.dumps(dict(r,source=kind))+'\n' for _ in range(q[name]['total'])),encoding='utf-8'); c.stage_manifest(stage,p,{key:c.metadata(f)})
            args=['--positions','20'];
            with patch.object(sys,'argv',['consolidate.py',*args]): consolidate.main()
            merged=list(c.records(self.root/'consolidated.jsonl')); self.assertEqual(len(merged),20)
            for name in ('chimera','binpack'):
                for split in ('train','val'):
                    self.assertEqual(sum(x['split']==split and ((x['source']=='binpack')==(name=='binpack')) for x in merged),q[name][split])
            c.stage_manifest('kraken_corpus_audit',p,{'consolidated':c.metadata(self.root/'consolidated.jsonl')},{'passed':True})
            with patch.object(sys,'argv',['prepare.py',*args]): prepare.main()
            m=c.read_json(self.root/'kraken_prepare.json'); self.assertEqual(m['records'],{'train':16,'val':4}); self.assertEqual(m['tokens']['train'],16*len(c.text_record(r))); self.assertEqual(np.fromfile(self.root/'val.bin',dtype='<u2').tolist(),[stoi[x] for x in c.text_record(r)*4])
    def test_token_block_full_coverage(self):
        p=self.root/'tokens.bin'; values=np.arange(260,dtype=np.uint16)%58; values.astype('<u2').tofile(p); ds=train.TokenBlocks(p,len(values)); self.assertEqual(ds.blocks,3); x,y,n=ds.batch([0,1,2],'cpu'); self.assertEqual(n,259); self.assertEqual(y[y!=-1].tolist(),values[1:].tolist()); self.assertEqual(int((y==-1).sum()),384-259)
    def test_train_verify_validate_and_checkpoint(self):
        torch.set_num_threads(1); torch.manual_seed(2); p=self.root/'tokens.bin'; np.array([i%8 for i in range(520)],dtype='<u2').tofile(p); ds=train.TokenBlocks(p,520); m=Toy(); opt=torch.optim.AdamW(m.parameters(),lr=0.01); a=SimpleNamespace(seed=42,batch=2,grad_accum=2,epochs=2,min_lr=.001,lr=.01,dtype='fp32',clip=1.0)
        before=train.evaluate(m,ds,2,'cpu','fp32','verify'); tl,lr=train.train_epoch(m,ds,opt,a,'cpu',1); after=train.evaluate(m,ds,2,'cpu','fp32','verify'); val=train.evaluate(m,ds,2,'cpu','fp32','validate'); self.assertTrue(math.isfinite(tl)); self.assertLess(after,before); self.assertAlmostEqual(after,val); self.assertLess(lr,a.lr)
        ck=self.root/'epoch-001.pt'; train.save_pt(ck,{'model':m.state_dict(),'optimizer':opt.state_dict(),'rng':train.rng_state('cpu')}); obj=torch.load(ck,weights_only=True,map_location='cpu'); other=Toy(); other.load_state_dict(obj['model']); self.assertAlmostEqual(train.evaluate(other,ds,2,'cpu','fp32','restored'),val); train.atomic_copy(ck,self.root/'best.pt'); self.assertEqual(c.digest(ck),c.digest(self.root/'best.pt'))
    def test_main_patience_and_resume(self):
        torch.set_num_threads(1); ckdir=self.root/'checkpoints'; ckdir.mkdir(); original=self.root/'original.pt'; torch.save({'model':Toy().state_dict()},original); meta=self.root/'meta.pkl'; meta.write_bytes(b'original vocabulary'); orig_hash=c.digest(original); args=['--positions','20','--device','cpu','--dtype','fp32','--epochs','5','--patience','2','--batch','2','--grad-accum','1']; p=c.plan(SimpleNamespace(positions=20,new_fraction=.7,val_fraction=.2,seed=42)); token_meta={}
        for s in ('train','val'):
            fp=self.root/(s+'.bin'); (np.arange(270,dtype=np.uint16)%8).astype('<u2').tofile(fp); token_meta[s]=c.metadata(fp)
        def load(path,device):
            ck=torch.load(path,map_location='cpu',weights_only=True); model=Toy(); model.load_state_dict(ck['model']); return model,ck
        real_eval=train.evaluate; val=iter([.5,.6,.7]);
        def evaluate(model,ds,batch,device,dtype,label):
            return next(val) if label.endswith('validate') else real_eval(model,ds,batch,device,dtype,label)
        with patch.object(c,'DATA',self.root),patch.object(train,'DATA',self.root),patch.object(train,'CK',ckdir),patch.object(train,'ensure_dirs'),patch.object(train,'original_assets',return_value=(original,meta,{})),patch.object(train,'load_model',side_effect=load),patch.object(train,'evaluate',side_effect=evaluate):
            c.stage_manifest('kraken_prepare',p,token_meta,{'tokens':{'train':270,'val':270}})
            with patch.object(sys,'argv',['train.py',*args]): train.main(); train.main()
            state=c.read_json(self.root/'kraken_training.json'); self.assertEqual(state['stop_reason'],'patience'); self.assertEqual(len(state['history']),3); self.assertEqual(state['best_epoch'],1); self.assertEqual(c.digest(ckdir/'best.pt'),c.digest(ckdir/'epoch-001.pt')); self.assertEqual(c.digest(original),orig_hash)
            with patch.object(sys,'argv',['train.py',*args,'--lr','0.001']),self.assertRaises(RuntimeError): train.main()
    def test_all_parsers_help(self):
        import subprocess
        for name in ('preflight','download_chimera','download_binpack','chimera_convert','binpack_convert','consolidate','corpus_audit','prepare','train','validate','benchmark_bk'):
            proc=subprocess.run([sys.executable,str(Path(__file__).with_name(name+'.py')),'--help'],capture_output=True,text=True); self.assertEqual(proc.returncode,0,(name,proc.stderr))

if __name__=='__main__': unittest.main()
