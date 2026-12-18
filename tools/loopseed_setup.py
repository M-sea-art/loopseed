"""Optional offline, project-local skill setup. No host configuration or execution."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile

SOURCE = Path(__file__).resolve().parents[1]
SKILLS = ("loopseed", "loopseed-elevate", "loopseed-reframe", "loopseed-sharpen")
RECEIPT = ".loopseed-install.json"
LOCK = ".loopseed-install.lock"


class SetupError(RuntimeError):
    pass


def plain(path: Path) -> None:
    # Also reject paths resolving through Windows junctions or linked ancestors.
    if path.is_symlink() or path.resolve() != path:
        raise SetupError(f"Linked path is not a safe setup destination or input: {path}")


def present(path: Path) -> bool:
    return path.exists() or path.is_symlink()


def fingerprint(root: Path) -> str:
    """Hash names, structure and file bytes; ignore only ordinary Python caches."""
    plain(root)
    if not root.is_dir():
        raise SetupError(f"Not a skill directory: {root}")
    entries = []

    def visit(folder: Path) -> None:
        for path in sorted(folder.iterdir(), key=lambda p: p.name):
            # Inspect each directory before descending, including Windows junctions.
            plain(path)
            rel = path.relative_to(root).as_posix()
            if path.name == "__pycache__":
                if not path.is_dir():
                    raise SetupError(f"Unexpected Python cache: {path}")
                for child in path.iterdir():
                    plain(child)
                    if not child.is_file() or child.suffix != ".pyc":
                        raise SetupError(f"Unexpected content in Python cache: {child}")
                continue
            if path.is_dir():
                entries.append([rel, "directory"])
                visit(path)
            elif path.is_file():
                entries.append([rel, hashlib.sha256(path.read_bytes()).hexdigest()])
            else:
                raise SetupError(f"Not an ordinary file or directory: {path}")

    visit(root)
    entries.sort(key=lambda item: item[0])
    return hashlib.sha256(json.dumps(entries, ensure_ascii=True).encode()).hexdigest()


def layout(source: Path, project: Path, skills_dir: str) -> tuple[Path, Path, Path]:
    source = source.resolve(strict=True)
    project = project.resolve(strict=True)
    if not project.is_dir():
        raise SetupError("The target project must be an existing directory.")
    rel = Path(skills_dir)
    if rel.anchor or not rel.parts or any(
        p == ".." or p.casefold() in {".git", ".loopseed"} for p in rel.parts
    ):
        raise SetupError("--skills-dir must be a safe, nonempty project-relative directory.")
    target = project
    for part in rel.parts:
        target = target / part
        plain(target)
        if present(target) and not target.is_dir():
            raise SetupError(f"Not a directory: {target}")
    src = source / "skills"
    plain(src)
    if target.is_relative_to(src) or src.is_relative_to(target):
        raise SetupError("Source and destination skill trees must not overlap.")
    return src, project, target


def read_receipt(target: Path) -> dict[str, str] | None:
    path = target / RECEIPT
    plain(path)
    if not present(path):
        return None
    if not path.is_file():
        raise SetupError(f"Invalid installation receipt: {path}")
    value = json.loads(path.read_text(encoding="utf-8"))
    hashes = value.get("trees") if isinstance(value, dict) else None
    if (
        not isinstance(value, dict) or value.get("format") != 1
        or not isinstance(hashes, dict) or set(hashes) != set(SKILLS)
        or any(not isinstance(v, str) or not re.fullmatch(r"[0-9a-f]{64}", v)
               for v in hashes.values())
    ):
        raise SetupError(f"Invalid installation receipt: {path}")
    return hashes


def inspect(src: Path, target: Path) -> tuple[dict[str, str], list[dict[str, str]]]:
    previous = read_receipt(target)
    hashes, actions = {}, []
    for name in SKILLS:
        origin, dest = src / name, target / name
        if not (origin / "SKILL.md").is_file():
            raise SetupError(f"Incomplete source package: {origin}")
        incoming = fingerprint(origin)
        hashes[name] = incoming
        plain(dest)
        if not present(dest):
            action = "install"
        else:
            current = fingerprint(dest)
            if current == incoming:
                action = "current"
            elif previous is not None and current == previous[name]:
                action = "update"
            else:
                action = "conflict"
        actions.append({"skill": name, "action": action})
    return hashes, actions


def apply_plan(src: Path, target: Path, hashes: dict[str, str], actions: list[dict[str, str]]) -> None:
    """Stage before replacing; restore prior trees on an ordinary apply failure."""
    stage = Path(tempfile.mkdtemp(prefix=".loopseed-stage-", dir=target))
    candidates, backups = stage / "candidates", stage / "backups"
    installed, saved = [], []
    keep_stage = False
    try:
        candidates.mkdir()
        backups.mkdir()
        changed = [item["skill"] for item in actions if item["action"] != "current"]
        for name in changed:
            shutil.copytree(src / name, candidates / name, symlinks=True,
                            ignore=shutil.ignore_patterns("__pycache__"))
            if fingerprint(candidates / name) != hashes[name]:
                raise SetupError(f"Source changed while preparing {name}. Retry from a stable checkout.")
        receipt = stage / RECEIPT
        receipt.write_text(json.dumps({"format": 1, "trees": hashes}, indent=2) + "\n", encoding="utf-8")
        try:
            for name in changed:
                dest = target / name
                if present(dest):
                    os.replace(dest, backups / name)
                    saved.append(name)
                os.replace(candidates / name, dest)
                installed.append(name)
            if any(fingerprint(target / name) != hashes[name] for name in SKILLS):
                raise SetupError("Installed skill bytes do not match the source.")
            # The receipt is the last commit point; no prior receipt is modified on failure.
            if read_receipt(target) != hashes:
                os.replace(receipt, target / RECEIPT)
        except BaseException:
            try:
                for name in reversed(installed):
                    os.replace(target / name, candidates / name)
                for name in reversed(saved):
                    os.replace(backups / name, target / name)
            except OSError as exc:
                keep_stage = True
                raise SetupError(f"Rollback incomplete. Preserve {stage} and the setup lock; inspect before retrying.") from exc
            raise
    finally:
        if not keep_stage:
            shutil.rmtree(stage)


def setup(source: Path, project: Path, skills_dir: str, apply: bool = False) -> dict:
    src, project, target = layout(source, project, skills_dir)
    lock = target / LOCK
    if present(lock) or any(target.glob(".loopseed-stage-*")):
        raise SetupError(f"Setup recovery may be needed in {target}. Inspect the lock or staging directory before retrying.")
    hashes, actions = inspect(src, target)
    conflict = any(item["action"] == "conflict" for item in actions)
    status = "conflict" if conflict else "planned"
    if apply and not conflict:
        target.mkdir(parents=True, exist_ok=True)
        plain(target)
        lock.mkdir()
        try:
            # Recheck after acquiring the lock; another setup may have completed.
            hashes, actions = inspect(src, target)
            conflict = any(item["action"] == "conflict" for item in actions)
            if conflict:
                status = "conflict"
            else:
                if any(item["action"] != "current" for item in actions) or read_receipt(target) != hashes:
                    apply_plan(src, target, hashes, actions)
                status = "verified_copy"
        finally:
            # An interrupted/failed rollback leaves its staging directory for manual recovery.
            if not any(target.glob(".loopseed-stage-*")):
                lock.rmdir()
    return {
        "status": status,
        "project": str(project),
        "skills_dir": str(target),
        "skills": actions,
        "source_tree_sha256": hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest(),
        "copy_verified": status == "verified_copy" or all(a["action"] == "current" for a in actions),
        "host_discovery": "not_verified",
        "host_activation": "not_verified",
        "behavior_verification": "not_verified",
        "hooks": "not_installed_by_this_tool",
        "execution_authorized": False,
        "next": (
            "No skills changed. Preserve or reconcile conflicting local trees before retrying."
            if conflict else "List skills in the host, then check selection in a fresh conversation and inspect the result. Copying does not authorize execution."
            if apply else "Review the plan, then add --apply if this destination and changes are authorized."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, required=True, help="existing target project root")
    parser.add_argument("--skills-dir", required=True, help="actual project-relative skill-loader directory")
    parser.add_argument("--apply", action="store_true", help="apply the plan; default is read-only")
    args = parser.parse_args()
    try:
        result = setup(SOURCE, args.project, args.skills_dir, args.apply)
    except (OSError, ValueError, RuntimeError) as exc:
        print(json.dumps({"status": "error", "message": str(exc)}, ensure_ascii=True))
        return 1
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return 2 if result["status"] == "conflict" else 0


if __name__ == "__main__":
    raise SystemExit(main())
