import contextlib
import io
import unittest
from unittest.mock import patch
import kraken_progress as p


class FakeTTY(io.StringIO):
    def isatty(self): return True


class ProgressTests(unittest.TestCase):
    def tearDown(self): p.finish_active()

    def test_width_and_exact_metrics(self):
        for width in (79,99,119,159):
            for n in (0,61865984,242221056,1926842390):
                line=p.format_line('Download training-puzzle-positions.txt',1926842390,n,'bytes','00:04:15',width=width)
                self.assertIsNotNone(line); self.assertLessEqual(len(line),width)
                self.assertIn('ETA=00:04:15',line)
                self.assertIn(f'{n}/1926842390',line.replace(',',''))
                self.assertIn(str(1926842390-n),line.replace(',',''))
                self.assertRegex(line,r'\[[█░]+\]')
                self.assertIn(f'{100*n/1926842390:.2f}%',line)

    def test_loss_and_phase_survive_narrow_width(self):
        for phase in ('train','verify','validate'):
            for width in (79,99,119,159):
                for n in (0,123456789,1234567890):
                    line=p.format_line('Epoch 03/10 '+phase,1234567890,n,'target tokens','00:10:00','loss=0.345678 lr=3.000e-04',width)
                    self.assertIsNotNone(line,(phase,width,n)); self.assertLessEqual(len(line),width)
                    self.assertIn('loss=0.345678',line); self.assertIn('ETA=00:10:00',line)
                    self.assertIn(f'{n}/1234567890',line.replace(',',''))

    def test_single_live_line_and_final_once(self):
        s=FakeTTY()
        with contextlib.redirect_stdout(s),patch.object(p.Progress,'_columns',return_value=80):
            bar=p.Progress('Download training-puzzle-positions.txt',1926842390,'bytes')
            bar.update(61865984,force=True); bar.update(242221056,force=True); bar.done(); bar.done()
        text=s.getvalue(); frames=text.split('\r'); live=[x.rstrip('\n') for x in frames[1:]]
        self.assertEqual(len(live),4); self.assertTrue(all(len(x)<=79 for x in live))
        self.assertEqual(text.count('\n'),2 if frames[0] else 1) # optional static heading only
        self.assertEqual(text.count('100.00%'),1); self.assertTrue(text.endswith('\n'))
        self.assertIn('ETA=00:00:00',text)

    def test_pipe_no_carriage_returns(self):
        s=io.StringIO()
        with contextlib.redirect_stdout(s):
            bar=p.Progress('Download file',100,'bytes'); bar.update(10,force=True); bar.update(50,force=True); bar.done(); bar.done()
        self.assertNotIn('\r',s.getvalue()); self.assertEqual(len(s.getvalue().splitlines()),2)

    def test_nested_line_ownership(self):
        s=FakeTTY()
        with contextlib.redirect_stdout(s),patch.object(p.Progress,'_columns',return_value=120):
            first=p.Progress('first',2); other=p.Progress('second',2); other.done(); first.done()
        self.assertEqual(s.getvalue().count('\n'),3)
        self.assertEqual(s.getvalue().count('100.00%'),2)

    def test_unknown_and_small_terminal(self):
        self.assertEqual(p.duration(None),'--:--:--')
        self.assertIsNone(p.format_line('long',1926842390,242221056,'bytes','00:03:00',width=30))

if __name__=='__main__': unittest.main()
