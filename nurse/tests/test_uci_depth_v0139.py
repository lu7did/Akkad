"""Regression: configured Depth becomes a local UCI go ceiling."""
import io
import json
import pathlib
import sys
import tempfile
import unittest
from unittest.mock import patch

from nurse.config import read_brain
from nurse.uci import Nurse, main


# Echo the exact command received by a real child process over the UCI wire.
CHILD = '''import sys
for incoming in sys.stdin:
    line = incoming.strip()
    if line == 'uci':
        print('id name Depth Recording Engine', flush=True)
        print('uciok', flush=True)
    elif line == 'isready':
        print('readyok', flush=True)
    elif line.startswith('go '):
        print('info string received ' + line, flush=True)
        print('bestmove e2e4', flush=True)
    elif line == 'quit':
        break
'''


class UciDepthTests(unittest.TestCase):
    def profile(self, **overrides):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        path = pathlib.Path(temp.name) / 'brains.json'
        cfg = dict(type='uci', player=sys.executable, evaluator='null',
                   args=['-u', '-c', CHILD], tmax=250, timeout=1000)
        cfg.update(overrides)
        path.write_text(json.dumps({'brains': {'fishy': cfg}}), encoding='utf8')
        return path

    def nurse(self, **overrides):
        n = Nurse(self.profile(**overrides), 'fishy', io.StringIO())
        self.addCleanup(n._drop_transport)
        return n

    def test_configured_depth_and_time(self):
        n = self.nurse(Depth=8)
        for command, expected, budget in (
            ('go', 'go depth 8 movetime 250', 250),
            ('go movetime 100', 'go depth 8 movetime 100', 100),
            ('go movetime 1000', 'go depth 8 movetime 250', 250),
            ('go wtime 3000 btime 5000 winc 20 binc 20', 'go depth 8 movetime 250', 250),
            ('go infinite', 'go depth 8 movetime 250', 250),
        ):
            with self.subTest(command=command):
                self.assertEqual(n._bounded_go(command), (expected, budget))

    def test_explicit_depth_is_capped_not_replaced_by_default(self):
        n = self.nurse(Depth=8)
        for requested, effective in [(4, 4), (8, 8), (20, 8)]:
            with self.subTest(requested=requested):
                self.assertEqual(n._bounded_go(f'go depth {requested}'),
                                 (f'go depth {effective} movetime 250', 250))
        for invalid in ('0', '-1', '1.5', 'abc'):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                n._bounded_go('go depth ' + invalid)

    def test_other_limits_and_searchmoves(self):
        n = self.nurse(Depth=8)
        self.assertEqual(n._bounded_go('go depth 20 nodes 99 mate 2 searchmoves e2e4 d2d4'),
                         ('go nodes 99 mate 2 depth 8 movetime 250 searchmoves e2e4 d2d4', 250))
        self.assertEqual(n._bounded_go('go searchmoves e2e4'),
                         ('go depth 8 movetime 250 searchmoves e2e4', 250))

    def test_no_depth_config_preserves_behavior(self):
        n = self.nurse()
        self.assertEqual(n._bounded_go('go'), ('go movetime 250', 250))
        self.assertEqual(n._bounded_go('go depth 12'), ('go depth 12 movetime 250', 250))
        self.assertEqual(n._bounded_go('go nodes 100 searchmoves e2e4'),
                         ('go nodes 100 movetime 250 searchmoves e2e4', 250))

    def test_non_uci_types_are_unchanged(self):
        n = self.nurse(type='external', player='external', url='localhost:6200', Depth=8)
        self.assertEqual(n._bounded_go('go'), ('go movetime 250', 250))
        self.assertEqual(n._bounded_go('go depth 12'), ('go depth 12 movetime 250', 250))
        n = self.nurse(type='nurse', player='random.py', args=[], Depth=8)
        self.assertEqual(n._bounded_go('go'), ('go movetime 250', 250))

    def test_invalid_config_depth(self):
        for invalid in (0, -1, True, 8.5, None, '8', 'bad'):
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, 'Depth'):
                read_brain(self.profile(Depth=invalid), 'fishy')

    def test_wire_to_real_subprocess(self):
        n = self.nurse(Depth=8)
        n.dispatch('isready')
        n.dispatch('position startpos')
        for command, expected in [('go movetime 1000', 'go depth 8 movetime 250'),
                                  ('go depth 3 movetime 120', 'go depth 3 movetime 120')]:
            n._search_worker(command)
            self.assertIn('info string received ' + expected + '\n', n.out.getvalue())
        self.assertEqual(n.out.getvalue().count('bestmove e2e4'), 2)

    def test_cli_override(self):
        path = self.profile(Depth=8)
        with patch.object(Nurse, 'run', autospec=True,
                          side_effect=lambda n: self.assertEqual(n._bounded_go('go'),
                          ('go depth 6 movetime 250', 250)) or 0):
            self.assertEqual(main(['--brains', str(path), '--id', 'fishy', '--depth', '6']), 0)
        with patch.object(Nurse, 'run', autospec=True) as run:
            self.assertEqual(main(['--brains', str(path), '--id', 'fishy', '--depth', '0']), 2)
            run.assert_not_called()


if __name__ == '__main__':
    unittest.main()
