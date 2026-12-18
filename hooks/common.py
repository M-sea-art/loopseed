"""Shared, dependency-free helpers for LoopSeed lifecycle hooks."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

# The plugin hooks and the standalone skill CLI use the same note format.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "loopseed" / "scripts"))
from loopseed_relay import (
    ONE_SHOTTED_STATE, RELAY_FILENAME, TERMINAL_STATES, read_relay,
    read_project_state, state_status, vision_within_deadline,
)


def read_event() -> dict[str, Any]:
    try:
        value = json.load(sys.stdin)
    except (json.JSONDecodeError, OSError):
        return {}
    return value if isinstance(value, dict) else {}


def project_root(cwd: str | None) -> Path | None:
    if not cwd:
        return None
    try:
        current = Path(cwd).expanduser().resolve()
    except (OSError, RuntimeError):
        return None
    if not current.exists():
        return None
    if current.is_file():
        current = current.parent
    for candidate in (current, *current.parents):
        if (candidate / ".git").exists():
            return candidate
    return current


def load_state(cwd: str | None) -> tuple[Path | None, dict[str, Any], str]:
    """Give a strict run precedence until an explicit vision names its finished run."""
    root = project_root(cwd)
    if root is None:
        return None, {}, "none"

    return read_project_state(root)


def session_state(event: dict[str, Any]):
    """A project note can inform any session. Execution hooks belong to one session."""
    _, state, mode = load_state(event.get("cwd"))
    session = event.get("session_id")
    if mode != "vision" and not (
        isinstance(session, str) and session.strip() and session == state.get("hook_session_id")
    ):
        return {}, mode
    return state, mode


def compact(value: Any, limit: int = 320) -> str:
    if value is None:
        return ""
    normalized = " ".join(str(value).split())
    if len(normalized) <= limit:
        return normalized
    return normalized[: limit - 1].rstrip() + "…"


def emit(value: dict[str, Any]) -> None:
    json.dump(value, sys.stdout, ensure_ascii=False)
    sys.stdout.write("\n")
