"""Bounded replay of local, reversible method changes. Standard library only."""
from __future__ import annotations

import hashlib
import json
import re
import sys
import time
from pathlib import Path
from typing import Callable, Iterable, NamedTuple

from loopseed_relay import _unsafe, project_status
from one_shotted_io import write_json_atomic

_NAME = re.compile(r"[a-z][a-z0-9_-]{0,39}")
_LIMIT = 32
_EMPTY = frozenset()


def _file(root: Path, writing: bool) -> Path:
    state = project_status(root)
    if state["mode"] == "one-shotted" or state["status"] not in {"ACTIVE", "NONE"} or (
        state["status"] == "ACTIVE" and not state["resume_candidate"]
    ):
        raise ValueError("Unavailable for strict, stopped, expired or invalid state")
    path = root / ".loopseed" / "methods.json"
    if path.parent.exists() and not path.parent.is_dir():
        raise ValueError("Invalid project metadata directory")
    if _unsafe(path.parent) or _unsafe(path) or (path.exists() and not path.is_file()):
        raise ValueError("Unsafe method store")
    if writing and path.exists() and path.stat().st_nlink != 1:
        raise ValueError("Linked method store")
    return path


def _load(path: Path) -> dict:
    if not path.exists():
        return {}
    if path.stat().st_size > 131072:
        raise ValueError("Oversized method store")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or len(data) > _LIMIT:
        raise ValueError("Invalid method store")
    for key, row in data.items():
        if (not re.fullmatch("[a-f0-9]{64}", key) or not isinstance(row, dict)
                or set(row) != {"changes", "case", "before", "after"}
                or not isinstance(row["changes"], list) or not 1 <= len(row["changes"]) <= 16
                or not all(isinstance(x, str) and _NAME.fullmatch(x) for x in row["changes"])
                or len(set(row["changes"])) != len(row["changes"])
                or not isinstance(row["case"], str) or not re.fullmatch("[a-f0-9]{64}", row["case"])
                or any(type(row[k]) is not int or not 0 <= row[k] < 2**63 for k in ("before", "after"))
                or row["before"] <= row["after"]):
            raise ValueError("Invalid method evidence")
    return data


def _digest(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


class Observation(NamedTuple):
    """Optional public diagnostic tags. Never include grader answers or raw traces."""
    cost: int | None
    tags: tuple[str, ...] = ()


def host_turn(frame: dict) -> list:
    """Exchange one JSON line with the active agent through a trusted local driver."""
    print(json.dumps(frame, separators=(",", ":")), flush=True)
    line = sys.stdin.readline(4097)
    if not line or len(line) > 4096:
        raise ValueError("Missing or oversized host response")
    return json.loads(line)


def _options(reply, allowed, count):
    if not isinstance(reply, list) or len(reply) > count:
        raise ValueError("Expected a bounded array of proposals")
    for group in reply:
        if (not isinstance(group, list) or not 1 <= len(group) <= len(allowed)
                or not all(isinstance(x, str) and x in allowed for x in group)
                or len(group) != len(set(group))):
            raise ValueError("Proposal outside declared options")
    return [frozenset(group) for group in reply]


def probe(root: Path, scope: str, case: str, changes: Iterable[str],
          evaluate: Callable[[frozenset[str]], int | None | Observation], *,
          max_runs: int = 5, recall: bool = True, remember: bool = False,
          seconds: float = 10.0, propose: Callable[[dict], list] | None = None,
          confirm: Callable[[frozenset[str]], bool] | None = None,
          target: int | None = None) -> dict:
    """Replay a trusted local evaluator. None rejects a variant, lower integer wins.

    The empty set is the incumbent. The caller fixes the snapshots and checks,
    including controls, and enforces per-call limits. No code is loaded from memory.
    """
    root = Path(root).resolve(strict=True)
    names = tuple(changes)
    if (not isinstance(scope, str) or not scope.strip() or not isinstance(case, str)
            or not case.strip() or not 1 <= len(names) <= 16
            or not all(isinstance(n, str) and _NAME.fullmatch(n) for n in names)
            or len(set(names)) != len(names) or isinstance(changes, (str, set, frozenset))):
        raise ValueError("Provide a versioned scope, case and 1..16 ordered unique change IDs")
    if (type(max_runs) is not int or not 1 <= max_runs <= 32
            or type(seconds) not in (float, int) or not 0 < seconds <= 300
            or type(remember) is not bool or type(recall) is not bool):
        raise ValueError("Invalid replay limits or memory switches")
    if propose is not None and not callable(propose):
        raise ValueError("Expected a trusted host callback")
    if confirm is not None and not callable(confirm):
        raise ValueError("Expected a trusted control check")
    if target is not None and (type(target) is not int or target < 0 or
                               propose is None or confirm is None):
        raise ValueError("Early reuse requires a model, control and nonnegative target")
    start = time.monotonic()
    path = _file(root, remember)
    data = _load(path) if recall or remember else {}
    primary = _digest(json.dumps([scope, sorted(names)]))
    fallback = None
    if propose is not None:
        # Keep the last different success as well as the latest one. A specific
        # recipe must not crowd out a general one on a narrower next task.
        primary = _digest(json.dumps(["model-v1", scope]))
        fallback = _digest(json.dumps(["model-previous-v1", scope]))
    key = primary
    prior = _EMPTY
    if recall:
        for slot in (primary, fallback):
            if slot not in data:
                continue
            stored = frozenset(data[slot]["changes"])
            if stored.issubset(names):
                prior, key = stored, slot
                break
            if propose is None:
                raise ValueError("Unknown stored change")
            if not prior:
                prior, key = stored.intersection(names), slot
    scores = {}
    tags = {}
    turns = 0
    rejected = False
    confirmed = None
    tested = _EMPTY
    # An independent check consumes an evaluation, even on rejection.
    limit = max_runs if confirm is None else max(1, max_runs - 1)
    best = _EMPTY
    timed_out = False

    def run(ids):
        nonlocal best, timed_out
        if ids in scores or len(scores) >= limit or timed_out:
            return
        if time.monotonic() - start >= seconds:
            timed_out = True
            return
        value = evaluate(ids)
        if isinstance(value, Observation):
            value, signals = value
            if (not isinstance(signals, tuple) or len(signals) > 8 or
                    not all(isinstance(t, str) and _NAME.fullmatch(t) for t in signals)):
                raise ValueError("Invalid diagnostic tags")
            tags[ids] = signals
        if value is not None and (type(value) is not int or not 0 <= value < 2**63):
            raise ValueError("Expected nonnegative integer cost or None")
        scores[ids] = value
        if time.monotonic() - start >= seconds:
            timed_out = True
        elif value is not None and value < scores[best]:
            best = ids

    run(_EMPTY)
    if _EMPTY not in scores:
        raise TimeoutError("No time left for a baseline")
    if scores[_EMPTY] is None:
        raise ValueError("Baseline failed a required check")

    def trials():
        return [dict(changes=sorted(ids), cost=v, **({"tags": list(tags[ids])} if ids in tags else {}))
                for ids, v in scores.items()]

    if propose is not None:
        # A previous configuration can save a model turn only after a fresh
        # local replay. A partial match cannot inherit the old score.
        if target is not None and scores[best] > target and prior and (
                len(prior) == len(data[key]["changes"])):
            run(prior)
        for stage, count in (("propose", 2), ("compose", 1)):
            if target is not None and scores[best] <= target:
                break
            room = limit - len(scores)
            if not room or timed_out or time.monotonic() - start >= seconds:
                break
            turns += 1
            frame = dict(stage=stage, allowed=list(names), count=min(room, count),
                         trials=trials(), prior=sorted(prior))
            if prior:
                row = data[key]
                frame.update(previous_costs=[row["before"], row["after"]],
                             same_case=row["case"] == _digest(case),
                             partial=len(prior) != len(row["changes"]))
            try:
                options = _options(propose(frame), names, min(room, count))
            except (ValueError, TimeoutError, EOFError, RecursionError):
                rejected = True
                break
            if not options:
                break
            for ids in options:
                run(ids)
                if target is not None and scores[best] <= target:
                    break
        timed_out = timed_out or time.monotonic() - start >= seconds
        if rejected:
            best = _EMPTY
    else:
        if prior:
            run(prior)
        # A failing combination need not invalidate every part. Bisect the hint
        # once, then add changes to the best replay actually observed.
        if prior and best == _EMPTY and len(prior) > 1:
            ordered = [n for n in names if n in prior]
            half = len(ordered) // 2
            run(frozenset(ordered[:half]))
            run(frozenset(ordered[half:]))
        for name in names:
            if len(scores) >= limit or timed_out:
                break
            if name not in best:
                run(best | {name})

    if best and not timed_out and confirm is not None:
        tested = best
        confirmed = confirm(best)
        if type(confirmed) is not bool:
            raise ValueError("Control must return bool")
        timed_out = time.monotonic() - start >= seconds
        if not confirmed:
            best = _EMPTY
    if timed_out:
        best = _EMPTY
    stale = prior and prior in scores and (
        scores[prior] is None or scores[prior] >= scores[_EMPTY])
    saved = False
    if propose is not None:
        # Retire only a fully matched, disproved hint. Never persist unconfirmed gains.
        stale = (prior and len(prior) == len(data[key]["changes"]) and
                 (stale or (confirmed is False and tested == prior)))
    promote = best and (propose is None or confirmed is True)
    if remember and not timed_out and not rejected and (promote or (not best and stale)):
        if _file(root, True) != path or _load(path) != data:
            raise ValueError("Project or memory changed during replay")
        if stale:
            data.pop(key, None)
        if best:
            previous = data.pop(primary, None)
            if fallback and previous and set(previous["changes"]) != best:
                data.pop(fallback, None)
                data[fallback] = previous
            data[primary] = dict(changes=sorted(best), case=_digest(case),
                                 before=scores[_EMPTY], after=scores[best])
        while len(data) > _LIMIT:
            del data[next(iter(data))]
        write_json_atomic(path, data)
        saved = True
    return dict(selected=sorted(best), recalled=sorted(prior), saved=saved,
                timed_out=timed_out, runs=len(scores) + int(confirmed is not None),
                turns=turns, rejected=rejected, confirmed=confirmed, trials=trials())
