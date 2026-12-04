"""Read project-root LoopSeed handoff metadata, including on hosts without hooks."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
from typing import Any

from one_shotted_types import VALID_PHASES

RELAY_FILENAME = ".loopseed.md"
STATE_FENCE = "loopseed-state"
ONE_SHOTTED_STATE = Path(".loopseed") / "one-shotted" / "state.json"
TERMINAL_STATES = {"VERIFIED", "BLOCKED", "ABORTED"}


def parse_fields(text: str) -> dict[str, str]:
    pattern = re.compile(
        rf"```{re.escape(STATE_FENCE)}\s*\n(?P<body>.*?)\n```",
        re.IGNORECASE | re.DOTALL,
    )
    match = pattern.search(text)
    if not match:
        return {}
    result: dict[str, str] = {}
    for raw_line in match.group("body").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip().lower()
        if key:
            result[key] = value.strip()
    return result


def read_relay(path: Path) -> dict[str, str]:
    try:
        return parse_fields(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError):
        return {}


def is_vision_relay(path: Path) -> bool:
    return path.is_file() and not path.is_symlink() and read_relay(path).get("mode") == "vision"


def state_status(state: dict[str, Any]) -> str:
    return str(state.get("status", "")).strip().upper()


def vision_within_deadline(state: dict[str, Any]) -> bool:
    if "deadline_utc" not in state:
        return True
    try:
        deadline = datetime.fromisoformat(state["deadline_utc"].replace("Z", "+00:00"))
    except (ValueError, TypeError, AttributeError):
        return False
    return deadline.tzinfo is not None and datetime.now(timezone.utc) < deadline


def _unsafe(path: Path) -> bool:
    try:
        return path.is_symlink() or path.resolve() != path
    except (OSError, RuntimeError):
        return True


def read_project_state(root: Path) -> tuple[Path | None, dict[str, Any], str]:
    """Select state at exactly this root; strict ownership takes precedence."""
    root = root.resolve()
    strict = root / ONE_SHOTTED_STATE
    # An unreadable or linked strict path must not wake a stale vision.
    for parent in (root / ".loopseed", strict.parent):
        if _unsafe(parent) or (parent.exists() and not parent.is_dir()):
            return strict, {}, "one-shotted"
    strict_state = None
    if _unsafe(strict):
        return strict, {}, "one-shotted"
    if strict.exists():
        try:
            value = json.loads(strict.read_text(encoding="utf-8-sig")) if strict.is_file() else {}
        except (OSError, UnicodeError, json.JSONDecodeError):
            value = {}
        strict_state = value if isinstance(value, dict) else {}
        if state_status(strict_state) not in TERMINAL_STATES:
            phase = strict_state.get("phase")
            if state_status(strict_state) == "ACTIVE" and (
                not isinstance(phase, str) or phase not in VALID_PHASES
            ):
                return strict, {}, "one-shotted"
            return strict, strict_state, "one-shotted"

    relay = root / RELAY_FILENAME
    if _unsafe(relay) or (relay.exists() and not relay.is_file()):
        return (strict, strict_state, "one-shotted") if strict_state is not None else (relay, {}, "legacy")
    if relay.is_file():
        note = read_relay(relay)
        mode = "vision" if note.get("mode") == "vision" else "legacy"
        if strict_state is None:
            return relay, note, mode
        predecessor = note.get("after_one_shotted")
        if mode == "vision" and predecessor and predecessor == strict_state.get("run_id"):
            return relay, note, mode
    if strict_state is not None:
        return strict, strict_state, "one-shotted"
    return None, {}, "none"


def project_status(root: Path) -> dict[str, Any]:
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("--root must be the exact project directory.")
    path, state, mode = read_project_state(root)
    status = state_status(state)
    if path is None:
        status, reason = "NONE", "no_saved_state"
    elif status in TERMINAL_STATES:
        reason = "terminal_state"
    elif status != "ACTIVE":
        status, reason = "UNKNOWN", "invalid_or_unreadable_state"
    elif mode == "vision" and not vision_within_deadline(state):
        reason = "invalid_or_expired_deadline"
    else:
        reason = "active_state_requires_current_authority"
    result = {
        "mode": mode,
        "status": status,
        "state_path": path.relative_to(root).as_posix() if path is not None else None,
        "reason": reason,
        "resume_candidate": reason == "active_state_requires_current_authority",
        "execution_authorized": False,
        "completion_verified": False,
    }
    phase = state.get("phase")
    if mode == "one-shotted" and isinstance(phase, str) and phase in VALID_PHASES:
        result["phase"] = phase
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("status",))
    parser.add_argument("--root", required=True, type=Path)
    args = parser.parse_args()
    try:
        report = project_status(args.root)
    except (OSError, ValueError, RuntimeError) as exc:
        print(json.dumps({"status": "ERROR", "message": str(exc)}, ensure_ascii=True))
        return 1
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
