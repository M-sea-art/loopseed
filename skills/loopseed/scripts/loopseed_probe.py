"""Bounded replay of local, reversible method changes. Standard library only."""
from __future__ import annotations

import hashlib
import json
import re
import time
from pathlib import Path
from typing import Callable, Iterable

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
                or not isinstance(row["case"], str) or not re.fullmatch("[a-f0-9]{64}", row["case"])
                or any(type(row[k]) is not int or not 0 <= row[k] < 2**63 for k in ("before", "after"))
                or row["before"] <= row["after"]):
            raise ValueError("Invalid method evidence")
    return data


def _digest(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


def probe(root: Path, scope: str, case: str, changes: Iterable[str],
          evaluate: Callable[[frozenset[str]], int | None], *,
          max_runs: int = 5, recall: bool = True, remember: bool = False,
          seconds: float = 10.0) -> dict:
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
    start = time.monotonic()
    path = _file(root, remember)
    key = _digest(json.dumps([scope, sorted(names)]))
    data = _load(path) if recall or remember else {}
    prior = frozenset(data.get(key, {}).get("changes", ())) if recall else _EMPTY
    if not prior.issubset(names):
        raise ValueError("Unknown stored change")
    scores = {}
    best = _EMPTY
    timed_out = False

    def run(ids):
        nonlocal best, timed_out
        if ids in scores or len(scores) >= max_runs or timed_out:
            return
        if time.monotonic() - start >= seconds:
            timed_out = True
            return
        value = evaluate(ids)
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
        if len(scores) >= max_runs or timed_out:
            break
        if name not in best:
            run(best | {name})

    if timed_out:
        best = _EMPTY
    stale = prior and prior in scores and (
        scores[prior] is None or scores[prior] >= scores[_EMPTY])
    saved = False
    if remember and not timed_out and (best or stale):
        if _file(root, True) != path or _load(path) != data:
            raise ValueError("Project or memory changed during replay")
        data.pop(key, None)
        if best:
            data[key] = dict(changes=sorted(best), case=_digest(case),
                             before=scores[_EMPTY], after=scores[best])
        while len(data) > _LIMIT:
            del data[next(iter(data))]
        write_json_atomic(path, data)
        saved = True
    return dict(selected=sorted(best), recalled=sorted(prior), saved=saved,
                timed_out=timed_out, runs=len(scores),
                trials=[dict(changes=sorted(ids), cost=v) for ids, v in scores.items()])
