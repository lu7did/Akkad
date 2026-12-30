"""Offline regression tests for ELO_MIN/ELO_MAX (stdlib unittest + PyYAML)."""
import contextlib
import importlib.util
import io
from pathlib import Path
import sys
import tempfile
import time
import types
import unittest
from unittest.mock import patch

SRC = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC))
# No actual engine, chess board or server needed for this feature.
with patch.dict(sys.modules, {"chess": types.ModuleType("chess")}):
    spec = importlib.util.spec_from_file_location("fics_elo_range_v0234", SRC / "fics_uci.py")
    app = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(app)
app.History = lambda: types.SimpleNamespace(moves=[])


class EloRangeTests(unittest.TestCase):
    def new_bridge(self, minimum=1200, maximum=1800, **kwargs):
        args = dict(type="uci", accept=True, rated=True, unrated=True, ratedonly=False,
                    types={"standard", "blitz", "lightning"}, throtle=-1, repeat=60,
                    min_time=0, max_time=180, max_increment=180,
                    seek_timeout=15, seek_retry=60, no_accept=frozenset(),
                    no_request=frozenset(), ELO_MIN=minimum, ELO_MAX=maximum)
        args.update(kwargs)
        b = app.Bridge(types.SimpleNamespace(**args))
        b.username = "OurEngine"
        b.fics_ready = b.uci_ready = True
        b.ensure_uci = lambda: True
        b.maybe_search = lambda: None
        b.fics = types.SimpleNamespace(commands=[])
        b.fics.send = b.fics.commands.append
        return b

    def setUp(self):
        self.log = io.StringIO()
        self.redirect = contextlib.redirect_stderr(self.log)
        self.redirect.__enter__()
        self.addCleanup(self.redirect.__exit__, None, None, None)

    def incoming(self, b, elo, rated=False):
        rating = "rated" if rated else "unrated"
        value = f" ({elo})" if elo is not None else ""
        b.challenge_line(f"Challenge: Rival{value} {rating} blitz 5 0")
        return b.fics.commands

    def outgoing(self, b, elo, *, text=False, rated=False, n=10, player="Rival"):
        rating = "rated" if rated else "unrated"
        if text:
            b.seek_text_offer(f'{player} ({elo or ""}) seeking 5 0 {rating} blitz ("play {n}" to respond)')
        else:
            rt = f" rt={elo}" if elo is not None else ""
            b.seek_offer(f'<s> {n} w={player}{rt} t=5 i=0 r={"r" if rated else "u"} tp=blitz')
        return b.fics.commands

    def test_incoming_boundaries(self):
        for rating in (False, True):
            for elo, accept in [(1199, False), (1200, True), (1500, True), (1800, True), (1801, False)]:
                with self.subTest(elo=elo, rated=rating):
                    b = self.new_bridge()
                    self.assertEqual(self.incoming(b, elo, rating),
                                     [f'{"accept" if accept else "decline"} Rival'])

    def test_outgoing_boundaries_both_formats(self):
        for text in (False, True):
            for rated in (False, True):
                for elo, allowed in [(1199, False), (1200, True), (1500, True), (1800, True), (1801, False)]:
                    with self.subTest(elo=elo, text=text, rated=rated):
                        b = self.new_bridge()
                        expected = [f'match Rival {"rated" if rated else "unrated"} 5 0'] if allowed else []
                        self.assertEqual(self.outgoing(b, elo, text=text, rated=rated), expected)

    def test_optional_independent_and_equal_bounds(self):
        for lo, hi, elo, allowed in [(None, None, 9999, True), (1200, None, 1199, False),
                                     (1200, None, 3000, True), (None, 1800, 100, True),
                                     (None, 1800, 1801, False), (1500, 1500, 1500, True),
                                     (1500, 1500, 1501, False)]:
            with self.subTest(lo=lo, hi=hi, elo=elo):
                b = self.new_bridge(lo, hi)
                self.assertEqual(self.incoming(b, elo), [f'{"accept" if allowed else "decline"} Rival'])
                b = self.new_bridge(lo, hi)
                self.assertEqual(self.outgoing(b, elo), ["match Rival unrated 5 0"] if allowed else [])

    def test_unknown_elo_preserves_ratedonly(self):
        for elo in (None, "++++", "----", "Unr", "0P", "0", "abc"):
            for ratedonly in (False, True):
                with self.subTest(elo=elo, ratedonly=ratedonly):
                    b = self.new_bridge(ratedonly=ratedonly)
                    self.assertEqual(self.incoming(b, elo), [f'{"decline" if ratedonly else "accept"} Rival'])
                    for text in (False, True):
                        b = self.new_bridge(ratedonly=ratedonly)
                        self.assertEqual(self.outgoing(b, elo, text=text),
                                         [] if ratedonly else ["match Rival unrated 5 0"])

    def test_provisional_rating(self):
        for elo, allowed in [("1200P", True), ("1800p", True), ("1801P", False), ("1199P", False)]:
            b = self.new_bridge(ratedonly=True)
            self.assertEqual(self.incoming(b, elo), [f'{"accept" if allowed else "decline"} Rival'])
            b = self.new_bridge(ratedonly=True)
            self.assertEqual(self.outgoing(b, elo), ["match Rival unrated 5 0"] if allowed else [])

    def test_multiline_challenge(self):
        b = self.new_bridge()
        b.challenge_line("Challenge: Rival")
        b.challenge_line("(1199) unrated blitz 5 0")
        self.assertEqual(b.fics.commands, ["decline Rival"])
        b = self.new_bridge()
        b.challenge_line("Challenge: Rival (1500)")
        self.assertEqual(b.fics.commands, [])
        b.challenge_line("unrated blitz 5 0")
        self.assertEqual(b.fics.commands, ["accept Rival"])

    def test_pending_inbound_rechecked(self):
        b = self.new_bridge()
        b.uci_ready = False
        self.assertEqual(self.incoming(b, "1500P"), [])
        self.assertEqual(b.pending_challenge_elo, 1500)
        b.a.ELO_MAX = 1499
        b.engine_line("readyok")
        self.assertEqual(b.fics.commands, ["decline Rival"])
        self.assertIsNone(b.pending_challenge_elo)

    def test_pending_inbound_allowed_and_unknown(self):
        for elo in ("1500", "++++"):
            b = self.new_bridge()
            b.uci_ready = False
            self.assertEqual(self.incoming(b, elo), [])
            b.engine_line("readyok")
            self.assertEqual(b.fics.commands, ["accept Rival"])

    def test_new_out_of_range_challenge_cancels_queued_accept(self):
        b = self.new_bridge()
        b.uci_ready = False
        self.incoming(b, "1500")
        self.incoming(b, "2000")
        self.assertIsNone(b.pending_challenge)
        b.engine_line("readyok")
        self.assertEqual(b.fics.commands, ["decline Rival"])

    def test_pending_outbound_rechecked_on_readyok(self):
        b = self.new_bridge()
        b.uci_ready = False
        self.assertEqual(self.outgoing(b, "1500"), [])
        self.assertEqual(b.seek_pending, 10)
        b.seeks[10]["elo"] = 1801
        b.engine_line("readyok")
        self.assertEqual(b.fics.commands, [])
        self.assertIsNone(b.seek_pending)

    def test_outbound_does_not_stop_other_eligible_offers(self):
        b = self.new_bridge()
        self.outgoing(b, 2000, player="Outside", n=10)
        self.outgoing(b, 1200, player="Inside", n=11)
        self.assertEqual(b.fics.commands, ["match Inside unrated 5 0"])

    def test_existing_filters_still_apply(self):
        b = self.new_bridge(no_accept=frozenset({"rival"}))
        self.assertEqual(self.incoming(b, "++++"), ["decline Rival"])
        b = self.new_bridge(no_request=frozenset({"rival"}))
        self.assertEqual(self.outgoing(b, "++++"), [])
        b = self.new_bridge(throtle=60000)
        b.last_game_finished_at = time.monotonic()
        self.assertEqual(self.incoming(b, 1500), ["decline Rival"])
        self.assertEqual(self.outgoing(b, 1500), ["decline Rival"])
        b = self.new_bridge()
        b.repeat_until["rival"] = time.monotonic() + 60
        self.assertEqual(self.incoming(b, 1500), ["decline Rival"])
        self.assertEqual(self.outgoing(b, 1500), ["decline Rival"])
        b = self.new_bridge(rated=False)
        self.assertEqual(self.incoming(b, 1500, rated=True), ["decline Rival"])
        b = self.new_bridge(unrated=False)
        self.assertEqual(self.outgoing(b, 1500), [])

    def run_config(self, yaml_text, cli=()):
        seen = []
        class Stub:
            def __init__(self, a):
                seen.append(a)
            def run(self):
                pass
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "config.yml"
            f.write_text(yaml_text, encoding="utf-8")
            with patch.object(app, "Bridge", Stub), patch.object(sys, "argv", [
                "fics_uci.py", "--config", str(f), *cli
            ]):
                app.main()
        return seen[0].ELO_MIN, seen[0].ELO_MAX

    def test_config_defaults_null_and_yaml(self):
        for source, expected in [("", (None, None)), ("ELO_MIN: null\nELO_MAX: null", (None, None)),
                                 ("ELO_MIN: 1200\nELO_MAX: 1800", (1200, 1800)),
                                 ("ELO_MIN: 1200", (1200, None)), ("ELO_MAX: 1800", (None, 1800))]:
            self.assertEqual(self.run_config(source), expected)

    def test_cli_priority_and_aliases(self):
        self.assertEqual(self.run_config("ELO_MIN: 1200\nELO_MAX: 1800",
                                         ["--ELO_MIN", "1300"]), (1300, 1800))
        self.assertEqual(self.run_config("", ["--elo-min", "1200", "--elo_max", "2000"]), (1200, 2000))
        self.assertEqual(self.run_config("", ["--ELO_MAX", "1800"]), (None, 1800))

    def test_invalid_ranges(self):
        for text in ("ELO_MIN: -1", "ELO_MAX: true", "ELO_MIN: 1.2", 'ELO_MAX: "1800"',
                     "ELO_MIN: []", "ELO_MIN: 2000\nELO_MAX: 1000"):
            with self.subTest(text=text):
                with self.assertRaises(SystemExit) as cm:
                    self.run_config(text)
                self.assertEqual(cm.exception.code, 2)
        with self.assertRaises(SystemExit) as cm:
            self.run_config("", ["--ELO_MIN", "1800", "--ELO_MAX", "1200"])
        self.assertEqual(cm.exception.code, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
