"""Ten synthetic game diagnostic tasks. No service, model, network or game build."""
import argparse
from collections import Counter
import random
import json
import sys
import tempfile
from pathlib import Path
from time import perf_counter_ns

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "loopseed" / "scripts"))
from loopseed_probe import probe

FIELDS = ("audio", "camera", "fx", "ui", "rng", "events", "state", "clock")
# Each mutation is a separate required contrast against a healthy recording.
CASES = [
    ("arrival", {"state": "bed=vacant", "events": "pose-before-arrival"}),
    ("reservation", {"events": "double-claim", "state": "owners=2"}),
    ("hitstop", {"clock": "world-paused", "state": "input-locked"}),
    ("aim", {"state": "facing=away", "camera": "target-offscreen"}),
    ("reward", {"events": "grant-twice", "rng": "draw=2"}),
    ("skip", {"rng": "advanced", "ui": "receipt-hidden"}),
    ("fog", {"ui": "room-revealed", "state": "unseen-open"}),
    ("trail", {"fx": "stale-ribbon", "clock": "stale-frame"}),
    ("parry", {"audio": "late-impact", "events": "wrong-owner"}),
    ("resume", {"state": "lost-item", "events": "second-grant", "rng": "reset"}),
]


def fixture(case, mutations, seed):
    rows = [{key: f"{case}/{key}/{seed}/{tick}" for key in FIELDS} for tick in range(12)]
    pairs = []
    for i, (key, fault) in enumerate(mutations.items()):
        bad = [row.copy() for row in rows]
        bad[(seed + 3*i) % len(rows)][key] = fault
        pairs.append(bad)
    return rows, pairs


def evaluator(case, faults, seed):
    clean, bad = fixture(case, faults, seed)

    def score(drop):
        def project(rows):
            return json.dumps([{k: v for k, v in r.items() if k not in drop} for r in rows],
                              separators=(",", ":"), sort_keys=True).encode()
        control = project(clean)
        variants = [project(rows) for rows in bad]
        if len(set([control, *variants])) != len(variants) + 1:
            return None
        return len(control) + sum(map(len, variants))
    return score


def manual(score):
    # Fixed comparison proxy for the previous prose guidance, not a model run.
    best, cost = frozenset(), score(frozenset())
    for field in FIELDS[:4]:
        trial = best | {field}
        result = score(trial)
        if result is not None and result < cost:
            best, cost = trial, result
    return dict(selected=sorted(best), runs=5, recalled=[])


def replay(root, arm, cases=CASES):
    report = []
    for case, faults in cases:
        score = evaluator(case, faults, 1)
        start = perf_counter_ns()
        if arm == "manual":
            result = manual(score)
        else:
            result = probe(root, "diagnostic-fields/v1", case, FIELDS, score,
                           max_runs=5, recall=arm == "warm", remember=arm == "warm")
        elapsed = (perf_counter_ns() - start) / 1e6
        check = evaluator(case, faults, 17)
        full = check(frozenset())
        retained = check(frozenset(result["selected"]))
        if retained is None:
            raise AssertionError(f"Lost a diagnostic contrast on {case}")
        report.append(dict(task=case, full=full, retained=retained,
                           saved_pct=round(100*(1-retained/full), 2),
                           ms=round(elapsed, 3), **result))
    return report


# Fixed observations from a single interactive run, in FIELDS order, zero-based.
# No replay of a model is implied. The solver below receives only score and IDs.
OLD = ("01234", "012347", "01234", "02347", "01237", "", "", "", "1347", "02")


def agent_recheck(root, arm):
    attempts = Counter()
    rows = []
    for i, (case, faults) in enumerate(CASES):
        if arm == "old":
            selected = frozenset(FIELDS[int(n)] for n in OLD[i])
        else:
            order = sorted(FIELDS, key=lambda name: attempts[name])
            result = probe(root, "agent-fields/v1", case, order, evaluator(case, faults, 1),
                           max_runs=5, recall=arm == "warm", remember=arm == "warm")
            for trial in result["trials"]:
                attempts.update(trial["changes"])
            selected = frozenset(result["selected"])
        check = evaluator(case, faults, 17)
        cost = check(selected)
        if cost is None:
            raise AssertionError(f"Lost a contrast on {case}")
        rows.append(dict(task=case, selected=sorted(selected), bytes=cost))
    return rows


def permutations():
    totals = []
    for seed in range(50):
        cases = random.Random(seed).sample(CASES, len(CASES))
        with tempfile.TemporaryDirectory() as tmp:
            totals.append([sum(t["retained"] for t in replay(Path(tmp), arm, cases))
                           for arm in ("cold", "warm")])
    return dict(lower=sum(c > w for c, w in totals), equal=sum(c == w for c, w in totals),
                higher=sum(c < w for c, w in totals), totals=totals)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    for flag in ("reverse", "agents", "shuffle"):
        group.add_argument("--" + flag, action="store_true")
    args = parser.parse_args()
    cases = CASES[::-1] if args.reverse else CASES
    with tempfile.TemporaryDirectory() as tmp:
        if args.agents:
            report = {arm: agent_recheck(Path(tmp), arm) for arm in ("old", "cold", "warm")}
        elif args.shuffle:
            report = permutations()
        else:
            report = {arm: replay(Path(tmp), arm, cases) for arm in ("manual", "cold", "warm")}
        print(json.dumps(report, indent=2))
