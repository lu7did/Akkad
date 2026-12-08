"""Offline tests: actual export and backend loader, synthetic tensors and pinned-fixture hashes."""
import contextlib
import hashlib
import io
import json
import pickle
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import torch
import export_preview as ep
import backend
import train


class PreviewTests(unittest.TestCase):
    def test_no_completed_epoch(self):
        with tempfile.TemporaryDirectory() as d, patch.object(ep, 'DATA', Path(d)):
            with self.assertRaisesRegex(RuntimeError, 'No completed'):
                ep.export_preview()

    def test_export_and_load_best_while_later_epoch_exists(self):
        torch.set_num_threads(1)
        with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            root=Path(d); assets=root/'assets'/'kraken'; ck=assets/'checkpoints'; ck.mkdir(parents=True)
            data=root/'data'; data.mkdir(); original=root/'assets'/'chimera'; original.mkdir()
            upstream=root/'upstream'; upstream.mkdir()
            source=upstream/'model.py'
            source.write_text('import torch\nclass GPTConfig:\n def __init__(self, **kw): self.__dict__.update(kw)\nclass GPT(torch.nn.Module):\n def __init__(self, cfg):\n  super().__init__(); self.config=cfg; self.w=torch.nn.Parameter(torch.zeros(25269760,dtype=torch.float16))\n', encoding='utf-8')
            blob=backend.git_blob(source.read_bytes()); meta=original/'meta.pkl'
            chars=[chr(i) for i in range(32,90)]
            meta.write_bytes(pickle.dumps({'stoi':{c:i for i,c in enumerate(chars)},'itos':dict(enumerate(chars))}))
            meta_sha=hashlib.sha256(meta.read_bytes()).hexdigest(); meta_blob=backend.git_blob(meta.read_bytes())
            orig=original/'original.pt'; orig.write_bytes(b'original immutable fixture')
            cfg={'parent':ep.WEIGHTS_SHA,'model_blob':blob}; state={'config':cfg,'best_epoch':1,'best_loss':.4,'history':[{'epoch':1,'validate_loss':.4},{'epoch':2,'validate_loss':.5}],'latest':{'sha256':'unused'},'complete':False}
            (data/'kraken_training.json').write_text(json.dumps(state),encoding='utf-8')
            epoch1=ck/'epoch-001.pt'; torch.save({'model':{'w':torch.full((25269760,),.25,dtype=torch.float16)},'model_args':ep.EXPECTED_CONFIG,'epoch':1,'best_epoch':1,'best_loss':.4,'kraken_config':cfg},epoch1)
            # Deliberately leave best.pt absent: it may not yet have been copied by MON 9.
            (ck/'epoch-002.pt').write_bytes(b'later epoch must not be read'); final=assets/'kraken.pt'; final.write_bytes(b'final must remain unchanged')
            before=backend.sha256(epoch1); state_before=(data/'kraken_training.json').read_bytes()
            with patch.multiple(ep, ASSETS=assets,CK=ck,DATA=data,META_SHA=meta_sha,MODEL_BLOB=blob), patch.object(ep,'original_assets',return_value=(orig,meta,{})), patch.object(train,'UPSTREAM',upstream), patch.multiple(backend,ROOT=root,UPSTREAM=upstream,MODEL_BLOB=blob,META_SHA=meta_sha,META_BLOB=meta_blob):
                dest=ep.export_preview(); self.assertEqual(dest.name,'epoch-001-'+before[:12]); self.assertEqual(ep.export_preview(),dest)
                m=json.loads((dest/'manifest.json').read_text()); self.assertTrue(m['preview']); self.assertEqual(m['best_epoch'],1)
                model=backend.NanoGPT(dest,'cpu'); self.assertEqual(model.params,25269760); self.assertEqual(float(model.model.w[0]),.25); del model
                m['best_epoch']=2; (dest/'manifest.json').write_text(json.dumps(m));
                with self.assertRaisesRegex(ValueError,'preview provenance'): backend.NanoGPT(dest,'cpu')
                with self.assertRaisesRegex(RuntimeError,'provenance'): ep.export_preview()
            self.assertEqual(backend.sha256(epoch1),before); self.assertEqual((data/'kraken_training.json').read_bytes(),state_before); self.assertEqual(final.read_bytes(),b'final must remain unchanged'); self.assertEqual(orig.read_bytes(),b'original immutable fixture'); self.assertFalse((ck/'best.pt').exists())

if __name__=='__main__': unittest.main()
