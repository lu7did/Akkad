"""Offline regression for the actual 729-member T78 archive layout."""
import contextlib, io, sys, tempfile, unittest, zipfile
from pathlib import Path
from unittest.mock import patch
import download_binpack as d
import download_common as dc
import kraken_common as c
from binpack_convert import chunk_offsets

def frame(b): return b'BINP'+len(b).to_bytes(4,'little')+b
PAYLOAD=frame(b'abc')
class Tests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.root=Path(self.temp.name)
        self.output=contextlib.redirect_stdout(io.StringIO()); self.output.__enter__()
    def tearDown(self):
        self.output.__exit__(None,None,None); self.temp.cleanup()
    def archive(self, entries, p=None):
        p=p or self.root/'archive.zip'
        with zipfile.ZipFile(p,'w',compression=zipfile.ZIP_DEFLATED) as z:
            for name,data in entries: z.writestr(name,data)
        return p
    def test_single_renamed(self):
        with zipfile.ZipFile(self.archive([('README.txt',b'data'),('folder/unexpected-name.binpack',PAYLOAD)])) as z:
            self.assertEqual([i.filename for i in d.select_binpacks(z)],['folder/unexpected-name.binpack'])
    def test_no_payload(self):
        with zipfile.ZipFile(self.archive([('README',b'no')])) as z:
            with self.assertRaisesRegex(RuntimeError,'No BINP'): d.select_binpacks(z)
    def test_bad_member_not_silently_skipped(self):
        with zipfile.ZipFile(self.archive([('good.binpack',PAYLOAD),('bad.binpack',b'BINP')])) as z:
            with self.assertRaisesRegex(RuntimeError,'bad.binpack'): d.select_binpacks(z)
    def test_729_shards_cached_no_network(self):
        folder=self.root/'raw'/'binpack'; folder.mkdir(parents=True)
        p=folder/'T78-aug2022-bestmove.zip'
        entries=[(f'training-run3-test78-202208{1+i//24:02d}-{i%24:02d}23.bestmove-no-deblunder.binpack',frame(str(i).encode())+PAYLOAD) for i in range(729)]
        self.archive(entries[::-1],p)
        meta=c.metadata(p); meta['url']=d.KAGGLE; c.atomic_json(p.with_suffix('.zip.download.json'),meta)
        with patch.object(d,'RAW',self.root/'raw'),patch.object(d,'ensure_dirs'),patch.object(c,'DATA',self.root),patch.object(dc,'request',side_effect=AssertionError('network forbidden')) as request,patch.object(sys,'argv',['download_binpack.py']):
            d.main(); d.main(); request.assert_not_called()
        dest=folder/d.T78; self.assertEqual(dest.read_bytes(),b''.join(b for _,b in sorted(entries)))
        m=c.read_json(self.root/'kraken_binpack_download.json')['inputs']['binpack']
        self.assertEqual(m['archive_member_count'],729); self.assertEqual(m['chunks'],1458)
        self.assertEqual(len(chunk_offsets(dest)),1458); self.assertEqual(m['archive_sha256'],meta['sha256']); self.assertTrue(p.exists())
        self.assertEqual(c.check_meta(m),dest)
    def test_second_chunk_corrupt_atomic(self):
        dest=self.root/'combined.binpack'; dest.write_bytes(PAYLOAD)
        p=self.archive([('a.binpack',PAYLOAD),('b.binpack',PAYLOAD+b'bad')])
        with zipfile.ZipFile(p) as z:
            with self.assertRaisesRegex(RuntimeError,'b.binpack'): d.merge_binpacks(z,d.select_binpacks(z),dest)
        self.assertEqual(dest.read_bytes(),PAYLOAD); self.assertFalse(dest.with_suffix('.part').exists())
    def test_disk_space(self):
        from types import SimpleNamespace
        with zipfile.ZipFile(self.archive([('a.binpack',PAYLOAD)])) as z:
            with patch.object(d.shutil,'disk_usage',return_value=SimpleNamespace(free=0)):
                with self.assertRaisesRegex(RuntimeError,'Insufficient disk'): d.merge_binpacks(z,d.select_binpacks(z),self.root/'out.binpack')
    def test_duplicate_member(self):
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter('ignore',UserWarning); p=self.archive([('a.binpack',PAYLOAD),('a.binpack',PAYLOAD)])
        with zipfile.ZipFile(p) as z:
            with self.assertRaisesRegex(RuntimeError,'Duplicate BINP'): d.select_binpacks(z)
if __name__=='__main__': unittest.main()
