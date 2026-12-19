import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/loopseed/scripts"))
sys.path.insert(0, str(ROOT / "tools"))
from loopseed_probe import probe
from replay_methods import replay, CASES


class MethodTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.store = self.root / ".loopseed/methods.json"

    def check(self, score=lambda ids: 10-len(ids), **kw):
        return probe(self.root, kw.pop("scope", "v1"), "private-case", ("a", "b", "c"),
                     score, **kw)

    def test_no_writes_and_equal_cost_keeps_base(self):
        self.assertEqual(self.check(lambda ids: 5)["selected"], [])
        self.assertEqual(self.check()["selected"], ["a", "b", "c"])
        self.assertFalse(self.store.parent.exists())

    def test_combination_must_run_and_pass(self):
        result = self.check(lambda ids: None if {"a", "b"} <= ids else 20-len(ids))
        self.assertEqual(result["selected"], ["a", "c"])
        self.assertIn(dict(changes=["a","b"], cost=None), result["trials"])

    def test_recall_is_replayed_under_cap(self):
        self.check(remember=True)
        self.assertNotIn("private-case", self.store.read_text())
        self.assertEqual(self.check(max_runs=2)["selected"], ["a", "b", "c"])
        self.assertEqual(self.check(max_runs=2, recall=False)["selected"], ["a"])
        self.assertEqual(self.check(scope="v2")["recalled"], [])
        self.assertEqual(self.check(max_runs=1)["selected"], [])
        self.assertEqual(self.check(max_runs=1)["runs"], 1)

    def test_partial_recovery_and_retirement(self):
        self.check(remember=True)
        result = self.check(lambda ids: None if "a" in ids else 10-len(ids), remember=True)
        self.assertEqual(result["selected"], ["b", "c"])
        self.assertEqual(self.check()["recalled"], ["b", "c"])
        self.check(lambda ids: 10, remember=True)
        self.assertEqual(self.check()["recalled"], [])

    def test_overdue_result_discarded(self):
        with patch("loopseed_probe.time.monotonic", side_effect=[0,0,0,0,11]):
            result = self.check(remember=True)
        self.assertTrue(result["timed_out"])
        self.assertFalse(self.store.exists())
        self.assertEqual(result["selected"], [])

    def test_no_time_for_baseline(self):
        with patch("loopseed_probe.time.monotonic", side_effect=[0, 20]):
            with self.assertRaises(TimeoutError):
                self.check(remember=True)
        self.assertFalse(self.store.exists())

    def test_invalid_inputs_and_errors_never_persist(self):
        for val in [None, -1, True, 1.5, 2**63]:
            with self.assertRaises(ValueError):
                self.check(lambda ids: val, remember=True)
        for bad in [0, 33, True]:
            with self.assertRaises(ValueError):
                self.check(max_runs=bad)
        with self.assertRaises(ZeroDivisionError):
            self.check(lambda ids: 1//0 if ids else 5, remember=True)
        self.assertFalse(self.store.exists())

    def test_corrupt_or_injected_store(self):
        self.check(remember=True)
        data = json.loads(self.store.read_text())
        for ids in [["unknown"], ["../outside"]]:
            next(iter(data.values()))["changes"] = ids
            self.store.write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                self.check(remember=True)
        self.assertEqual(self.check(recall=False)["recalled"], [])

    def test_symlink_store(self):
        self.store.parent.mkdir()
        target = self.root / "outside"
        target.write_text("{}")
        try:
            self.store.symlink_to(target)
        except OSError:
            self.skipTest("Symlinks unavailable")
        with self.assertRaises(ValueError):
            self.check(remember=True)
        self.assertEqual(target.read_text(), "{}")

    def test_stopped_and_strict_state(self):
        handoff = self.root / ".loopseed.md"
        handoff.write_text("```loopseed-state\nmode=vision\nstatus=ABORTED\n```")
        with self.assertRaises(ValueError):
            self.check(remember=True)
        handoff.unlink()
        state = self.store.parent / "one-shotted/state.json"
        state.parent.mkdir(parents=True)
        state.write_text('{"status":"ACTIVE","phase":"VERIFY"}')
        with self.assertRaises(ValueError):
            self.check(remember=True)
        self.assertFalse(self.store.exists())

    def test_changed_memory_preserved(self):
        self.check(remember=True)
        def mutate(ids):
            self.store.write_text("{}")
            return 10-len(ids)
        with self.assertRaises(ValueError):
            self.check(mutate, remember=True)
        self.assertEqual(self.store.read_text(), "{}")

    def test_bounded_store(self):
        for i in range(34):
            self.check(remember=True, scope=str(i))
        self.assertEqual(len(json.loads(self.store.read_text())),32)
        self.assertEqual(self.check(scope="0")["recalled"], [])

    def test_ten_task_ablation(self):
        cold = replay(self.root, "cold")
        warm = replay(self.root, "warm")
        self.assertEqual(len(warm),len(CASES))
        self.assertFalse(warm[0]["recalled"])
        self.assertTrue(all(t["recalled"] for t in warm[1:]))
        self.assertTrue(all(t["runs"] <= 5 for t in warm+cold))
        self.assertLess(sum(t["retained"] for t in warm),sum(t["retained"] for t in cold))
