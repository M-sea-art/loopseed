"""Fail when skills/ changed since a base commit without a new, documented version."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ".codex-plugin/plugin.json"


def git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, encoding="utf-8"
    )
    if result.returncode:
        raise ValueError(result.stderr.strip() or f"git {args[0]} failed")
    return result.stdout


def version_at(root: Path, ref: str) -> tuple[int, ...]:
    version = str(json.loads(git(root, "show", f"{ref}:{MANIFEST}")).get("version", ""))
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError(f"{ref} has no MAJOR.MINOR.PATCH plugin version: {version!r}")
    return tuple(map(int, version.split(".")))


def check(root: Path, base: str) -> str:
    changed = git(root, "diff", "--name-only", base, "HEAD", "--", "skills/").splitlines()
    if not changed:
        return "skills/ unchanged"
    before, after = version_at(root, base), version_at(root, "HEAD")
    version = ".".join(map(str, after))
    if after <= before:
        raise ValueError(
            f"{len(changed)} file(s) under skills/ changed (first: {changed[0]}), but the version "
            f"went from {'.'.join(map(str, before))} to {version}; raise it in {MANIFEST}"
        )
    changelog = git(root, "show", "HEAD:CHANGELOG.md")
    if not re.search(rf"^## {re.escape(version)}(?:\s|$)", changelog, re.MULTILINE):
        raise ValueError(f"CHANGELOG.md has no '## {version}' entry")
    return f"skills/ changed, version raised to {version}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, help="commit to compare with HEAD")
    args = parser.parse_args()
    try:
        message = check(ROOT, args.base)
    except (OSError, ValueError) as exc:
        print(f"skill-version: FAIL: {exc}", file=sys.stderr)
        return 1
    print(f"skill-version: PASS: {message}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
