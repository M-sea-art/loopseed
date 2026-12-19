"""Replay recorded model turns against four real LoopSeed regression suites.

Requires a full checkout and Python 3.12 on Linux. Runs trusted historical
repository tests locally. No downloads, model API or installed changes.
"""
from __future__ import annotations

import ast
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/loopseed/scripts"))
from loopseed_probe import Observation, probe

CASES = [
    ("760227bc69a454ca715a2c01b4729fb356295a25", "vision", "vision"),
    ("9e8e4989d367f2399becf7bb1d782b9014324b20", "portable", "status"),
    ("61572edf53d766a1bbdc90bcd6d84422d36ff238", "session", "session"),
    ("61572edf53d766a1bbdc90bcd6d84422d36ff238", "install", "apply"),
]
# Frozen responses from the two independent host sessions. Within each case
# the first pair is proposed together, then at most one composition is tried.
WARM = [
    ([["recent"], ["added", "topic"]], [["edited", "recent"]]),
    ([["recent"], ["edited", "topic"]], []),
    ([["recent"], ["ownership", "topic"]], [["recent", "ownership"]]),
    ([["recent"], ["added", "topic"]], []),
]
COLD = [
    ([["recent", "topic"], ["added", "topic"]], [["topic", "added", "short"]]),
    ([["recent", "topic"], ["edited", "added", "short"]], []),
    ([["recent", "topic"], ["added", "ownership"]], []),
    ([["recent", "topic"], ["added", "short"]], []),
]
# Second live pair with early stopping. Empty tuples mark skipped calls.
LIVE_ON = [
    ([["recent"], ["topic", "edited"]], [["recent", "topic", "edited"]]),
    (),
    ([["edited"], ["recent", "ownership"]],),
    (),
]
LIVE_OFF = [
    ([["recent"], ["topic", "edited"]], [["recent", "topic"]]),
    ([["recent"], ["topic", "edited"]],),
    ([["recent"], ["ownership", "topic"]], [["recent", "ownership", "topic"]]),
    ([["recent"], ["topic", "edited"]],),
]
RUN = """
import unittest, sys, json
suite = unittest.TestLoader().discover('tests', pattern=sys.argv[1])
class Result(unittest.TestResult):
    def startTest(self, test):
        super().startTest(test)
        self.before = len(self.failures) + len(self.errors)
    def stopTest(self, test):
        if not any(t == test for t, _ in self.skipped):
            print(json.dumps([test._testMethodName, len(self.failures)+len(self.errors)>self.before]))
        super().stopTest(test)
suite.run(Result())
"""


def git(*args):
    return subprocess.check_output(["git", "--no-replace-objects", *args], cwd=ROOT)


def history(sha, label):
    test = "tests/test_ax_setup.py" if label == "install" else "tests/test_hooks.py"
    source = git("show", sha + ":" + test)

    def methods(src):
        return {n.name: ast.dump(n) for n in ast.walk(ast.parse(src))
                if isinstance(n, ast.FunctionDef) and n.name.startswith("test_")}

    old, new = methods(git("show", sha+"^:"+test)), methods(source)

    def run(rev):
        with TemporaryDirectory() as tmp:
            paths = ["hooks", "skills", "tools", "LICENSE"]
            if label == "install":
                paths.append("licenses")
            archive = git("archive", rev, *paths)
            with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
                tar.extractall(tmp, filter="data")
            (Path(tmp) / "tests").mkdir()
            (Path(tmp) / test).write_bytes(source)
            lines = subprocess.check_output([sys.executable, "-B", "-c", RUN, Path(test).name],
                                            cwd=tmp, text=True, timeout=90)
            return dict(map(json.loads, lines.splitlines()))

    red, green = run(sha+"^"), run(sha)
    if not any(red.values()) or any(green.values()) or red.keys() != green.keys():
        raise RuntimeError("Historical red/green control failed")
    return {n: (failed, "new" if n not in old else "edit" if old[n] != new[n] else "same")
            for n, failed in red.items()}


def compare(root, index, data, arms, remember, target=False):
    _, label, topic = CASES[index]
    allowed = ["short", "topic", "edited", "added", "recent"]
    if label == "session":
        allowed.append("ownership")

    def order(ids):
        def priority(name):
            kind = data[name][1]
            return -(4 * ("added" in ids and kind == "new") +
                     3 * ("edited" in ids and kind == "edit") +
                     3 * ("recent" in ids and kind != "same") +
                     2 * ("topic" in ids and topic in name) +
                     2 * ("ownership" in ids and "owner" in name) +
                     int("short" in ids and len(name) < 40))
        return sorted(data, key=priority)

    def positions(ids):
        return [j for j, n in enumerate(order(ids), 1) if data[n][0]]

    def score(ids):
        p = positions(ids)
        return Observation(sum(p), (label, f"first_{p[0]}", f"last_{p[-1]}"))

    base = positions(set())

    def control(ids):
        p = positions(ids)
        return sorted(order(ids)) == sorted(data) and p[0] <= base[0] and p[-1] <= base[-1]

    def replay(frame):
        return arms[index][int(frame["stage"] == "compose")]

    lower = len(base) * (len(base)+1) // 2
    if arms is None:
        result = probe(root, "unittest-greedy/v1", label, allowed,
                       lambda ids: score(ids).cost, remember=True)
        return dict(cost=score(result["selected"]).cost, selected=result["selected"])
    result = probe(root, "unittest-first-feedback/v1", label, allowed, score,
                   propose=replay, confirm=control, remember=remember, recall=remember,
                   target=lower if target else None)
    return dict(default=sum(base), recent=score({"recent"}).cost,
                cost=score(result["selected"]).cost, turns=result["turns"],
                selected=result["selected"], runs=result["runs"])


if __name__ == "__main__":
    datasets = [history(sha, label) for sha, label, _ in CASES]
    for name, responses, memory, target in [
            ("greedy", None, True, False),
            ("target-cold", LIVE_OFF, False, True), ("target-warm", LIVE_ON, True, True),
            ("blind-cold", COLD, False, False), ("blind-warm", WARM, True, False),
            ("fixed-cold", WARM, False, True), ("fixed-warm", WARM, True, True)]:
        with TemporaryDirectory() as tmp:
            rows = [compare(Path(tmp), i, data, responses, memory, target)
                    for i, data in enumerate(datasets)]
            print(name, json.dumps(rows))
