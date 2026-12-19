"""Host-generated configurations must never become execution authority."""
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/loopseed/scripts"))
from loopseed_probe import Observation, host_turn, probe


class HostTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.store = self.root / ".loopseed/methods.json"
        self.frames = []

    def propose(self, frame):
        self.frames.append(frame)
        return [["a"], ["b"]] if frame["stage"] == "propose" else [["a", "b"]]

    def replay(self, **overrides):
        kw = dict(scope="example/v1", case="private", changes=("a", "b", "c"),
                  evaluate=lambda ids: Observation(10-len(ids), ("local",)),
                  confirm=lambda ids: True, remember=True, propose=self.propose)
        return probe(self.root, **{**kw, **overrides})

    def test_measured_composition_not_union_by_assumption(self):
        result = self.replay(evaluate=lambda ids: {(): 20, ("a",): 7, ("b",): 8}.get(tuple(sorted(ids))))
        self.assertEqual(result["selected"], ["a"])
        self.assertEqual([t["cost"] for t in self.frames[1]["trials"]], [20,7,8])
        self.assertEqual((result["runs"],result["turns"]), (5,2))
        self.assertFalse("private" in json.dumps(self.frames))

    def test_interaction_greedy_cannot_find(self):
        def joint(ids):
            return 0 if ids == {"a","b"} else 10
        self.assertEqual(self.replay(propose=None, evaluate=joint)["selected"], [])
        self.assertEqual(self.replay(evaluate=joint)["selected"], ["a","b"])

    def test_host_line_exchange(self):
        with patch("sys.stdin",io.StringIO('[["a"],["b"]]\n[["a","b"]]\n')), patch("sys.stdout",io.StringIO()) as out:
            result = self.replay(propose=host_turn)
        frames = [json.loads(s) for s in out.getvalue().splitlines()]
        self.assertEqual([f["stage"] for f in frames],["propose","compose"])
        self.assertEqual(frames[1]["trials"][0]["tags"],["local"])
        self.assertTrue(result["confirmed"])

    def test_target_shortcut_requires_fresh_evaluation_and_control(self):
        self.replay()
        seen = []
        result = self.replay(case="second", changes=("b","a","d"), target=8,
                             confirm=lambda ids: not seen.append(ids))
        self.assertEqual((result["turns"],result["runs"]), (0,3))
        self.assertEqual(seen,[{"a","b"}])
        self.assertEqual(result["selected"],["a","b"])
        self.assertEqual(self.replay(target=10)["turns"],0)

    def test_partial_hint_and_scope(self):
        self.replay()
        self.replay(case="second", changes=("a","d"), propose=lambda f: self.frames.append(f) or [])
        self.assertTrue(self.frames[-1]["partial"])
        self.assertFalse(self.frames[-1]["same_case"])
        self.assertEqual(self.frames[-1]["prior"],["a"])
        self.assertEqual(self.replay(scope="example/v2")["recalled"],[])
        self.assertEqual(self.replay(propose=None)["recalled"],[])

    def test_specialization_does_not_erase_general_recipe(self):
        self.replay()
        self.replay(case="special", propose=lambda frame: [["a","b","c"]])
        result = self.replay(case="narrow", changes=("a","b"), target=8)
        self.assertEqual(result["turns"], 0)
        self.assertEqual(result["selected"], ["a","b"])
        self.assertLessEqual(len(json.loads(self.store.read_text())), 2)

    def test_control_veto_and_retirement(self):
        self.replay()
        result = self.replay(case="second", target=8, confirm=lambda ids: False)
        self.assertEqual(result["selected"],[])
        self.assertEqual(self.replay()["recalled"],[])

    def test_invalid_response_is_atomic(self):
        for response in ["x", [[]], [["not-allowed"]], [["a","a"]], [{"cmd":"x"}],
                         [["a"],["b"],["c"]]]:
            result = self.replay(propose=lambda frame: response)
            self.assertTrue(result["rejected"])
            self.assertEqual(result["runs"],1)
        self.assertFalse(self.store.exists())

    def test_no_saving_without_control(self):
        self.assertFalse(self.replay(confirm=None)["saved"])
        self.assertFalse(self.store.exists())
        with self.assertRaises(ValueError):
            self.replay(target=8, confirm=None)
        with self.assertRaises(ValueError):
            self.replay(confirm=lambda ids: 1)

    def test_limits_and_rejection_after_first_turn(self):
        result = self.replay(max_runs=2)
        self.assertEqual((result["runs"],result["turns"]), (1,0))
        result = self.replay(propose=lambda f: [["a"]] if f["stage"]=="propose" else [["x"]])
        self.assertEqual(result["selected"],[])
        self.assertFalse(self.store.exists())

    def test_time_and_tag_limits(self):
        with self.assertRaises(ValueError):
            self.replay(evaluate=lambda ids: Observation(1, ("raw data",)))
        with patch("loopseed_probe.time.monotonic",side_effect=[0,0,0,0,11,11]):
            result = self.replay()
        self.assertTrue(result["timed_out"])
        self.assertFalse(result["saved"])
