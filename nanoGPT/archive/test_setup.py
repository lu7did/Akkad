"""Offline installer tests; no network or original weights required."""
import contextlib, io, json, sys, tempfile, unittest, zipfile
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools/train'))
import setup

class Installer(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name)
    def tearDown(self): self.tmp.cleanup()
    def test_download_and_reuse(self):
        raw=b'test'; path=self.root/'asset'
        import hashlib
        sha=hashlib.sha256(raw).hexdigest()
        with patch.object(setup,'request',return_value=io.BytesIO(raw)) as r,contextlib.redirect_stdout(io.StringIO()):
            setup.download(path,'https://test.invalid',sha,len(raw));setup.download(path,'https://test.invalid',sha,len(raw))
        self.assertEqual(r.call_count,1); self.assertEqual(path.read_bytes(),raw)
    def test_corrupt_existing_not_overwritten(self):
        path=self.root/'asset';path.write_bytes(b'wrong')
        with patch.object(setup,'request') as req,self.assertRaises(ValueError): setup.download(path,'https://test.invalid','bad',5)
        req.assert_not_called();self.assertEqual(path.read_bytes(),b'wrong')
    def test_corrupt_download_not_published(self):
        path=self.root/'asset'
        with patch.object(setup,'request',return_value=io.BytesIO(b'wrong')),contextlib.redirect_stdout(io.StringIO()),self.assertRaises(ValueError): setup.download(path,'https://test.invalid','bad',5)
        self.assertFalse(path.exists())
    def test_pinned_snapshot(self):
        path=self.root/'upstream'; prefix='nanoGPT-'+setup.REVISION+'/'
        def download(zpath,*args):
            with zipfile.ZipFile(zpath,'w') as z:
                for n in ('model.py','train.py','sample.py','configurator.py','LICENSE','README.md'):z.writestr(prefix+n,b'model' if n=='model.py' else b'other')
        with patch.object(setup,'UPSTREAM',path),patch.object(setup,'MODEL_BLOB',setup.git_blob(b'model')),patch.object(setup,'download',side_effect=download) as fetch,contextlib.redirect_stdout(io.StringIO()):
            setup.install_upstream(); setup.install_upstream()
        self.assertEqual(fetch.call_count,1);self.assertEqual((path/'model.py').read_bytes(),b'model')
    def test_snapshot_rejects_traversal(self):
        path=self.root/'upstream'
        def download(zpath,*args):
            with zipfile.ZipFile(zpath,'w') as z:z.writestr('nanoGPT-'+setup.REVISION+'/../oops',b'oops')
        with patch.object(setup,'UPSTREAM',path),patch.object(setup,'download',side_effect=download),self.assertRaises(ValueError):setup.install_upstream()
        self.assertFalse(path.exists());self.assertFalse((self.root/'oops').exists())
    def test_equivalence_gate(self):
        (self.root/'etc').mkdir();(self.root/'data').mkdir()
        (self.root/'etc/reference.json').write_text(json.dumps({'contracts':[{'fen':'x','moves':['a','b'],'scores':{'a':-1.,'b':-2.}}]}))
        for delta in (0.00001,0.01):
            backend=SimpleNamespace(scores=lambda f,m:{'a':-1.+delta,'b':-2.},signature={},params=25269760)
            with patch.object(setup,'ROOT',self.root),patch.object(setup,'NanoGPT',return_value=backend),contextlib.redirect_stdout(io.StringIO()):
                if delta<.001:setup.validate('cpu')
                else:
                    with self.assertRaises(RuntimeError):setup.validate('cpu')
            self.assertEqual(json.loads((self.root/'data/setup_validation.json').read_text())['passed'],delta<.001)

if __name__=='__main__':unittest.main(verbosity=2)
