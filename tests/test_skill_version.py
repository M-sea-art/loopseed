from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import verify_skill_version as check


class SkillVersionTests(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.git("init", "-q")
        self.commit(skill="one", version="0.9.0", changelog="## 0.9.0\n")
        self.base = self.git("rev-parse", "HEAD").strip()

    def git(self, *args: str) -> str:
        identity = ("-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false")
        return subprocess.run(
            ["git", "-C", str(self.root), *identity, *args], check=True, capture_output=True, text=True
        ).stdout

    def commit(self, *, skill: str, version: str, changelog: str) -> None:
        for name, text in {
            "skills/demo/SKILL.md": skill,
            check.MANIFEST: json.dumps({"version": version}),
            "CHANGELOG.md": changelog,
        }.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        self.git("add", ".")
        self.git("commit", "-qm", "change")

    def test_other_changes_need_no_version(self) -> None:
        self.commit(skill="one", version="0.9.0", changelog="## 0.9.0\nTypo fixed.\n")
        self.assertIn("unchanged", check.check(self.root, self.base))

    def test_skill_change_needs_a_higher_version(self) -> None:
        for version in ("0.9.0", "0.8.9"):
            with self.subTest(version=version):
                self.commit(skill=f"two {version}", version=version, changelog=f"## {version}\n")
                with self.assertRaisesRegex(ValueError, "raise it"):
                    check.check(self.root, self.base)

    def test_new_version_needs_its_own_changelog_entry(self) -> None:
        self.commit(skill="two", version="0.10.0", changelog="## 0.10.01\n## 0.9.0\n")
        with self.assertRaisesRegex(ValueError, "CHANGELOG"):
            check.check(self.root, self.base)

    def test_documented_numeric_increase_passes(self) -> None:
        self.commit(skill="two", version="0.10.0", changelog="## 0.10.0 — 2026-12-27\n## 0.9.0\n")
        self.assertIn("0.10.0", check.check(self.root, self.base))

    def test_unknown_base_fails(self) -> None:
        with self.assertRaises(ValueError):
            check.check(self.root, "missing-ref")


if __name__ == "__main__":
    unittest.main()
