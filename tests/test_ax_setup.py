from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import loopseed_setup as tool


class PortableSetupTests(unittest.TestCase):
    def setUp(self) -> None:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.source = self.root / "source"
        self.project = self.root / "project with spaces"
        self.project.mkdir()
        for name in tool.SKILLS:
            skill = self.source / "skills" / name
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text(f"# {name}\n", encoding="utf-8")
        self.relative = ".agents/skills"
        self.target = self.project / self.relative

    def run_setup(self, apply=False):
        return tool.setup(self.source, self.project, self.relative, apply)

    def edit_source(self, name="loopseed"):
        (self.source / "skills" / name / "SKILL.md").write_text("# newer\n", encoding="utf-8")

    def test_plan_is_read_only_and_apply_is_idempotent(self):
        plan = self.run_setup()
        self.assertEqual(plan["status"], "planned")
        self.assertFalse(plan["copy_verified"])
        self.assertFalse(self.target.exists())
        report = self.run_setup(True)
        self.assertEqual(report["status"], "verified_copy")
        self.assertEqual(report["host_discovery"], "not_verified")
        self.assertTrue(report["copy_verified"])
        self.assertTrue(self.run_setup()["copy_verified"])
        self.assertEqual(report["host_activation"], "not_verified")
        self.assertEqual(report["behavior_verification"], "not_verified")
        self.assertFalse(report["execution_authorized"])
        receipt = self.target / tool.RECEIPT
        before = receipt.stat().st_mtime_ns
        self.assertTrue(all(x["action"] == "current" for x in self.run_setup(True)["skills"]))
        self.assertEqual(receipt.stat().st_mtime_ns, before)
        self.assertFalse((self.project / ".loopseed.md").exists())
        self.assertFalse((self.project / ".loopseed").exists())

    def test_update_preserves_unrelated_skills_and_ignores_ordinary_caches(self):
        self.run_setup(True)
        other = self.target / "another-skill"
        other.mkdir()
        (other / "SKILL.md").write_text("untouched", encoding="utf-8")
        cache = self.target / "loopseed" / "__pycache__"
        cache.mkdir()
        (cache / "helper.cpython-311.pyc").write_bytes(b"cache")
        self.edit_source()
        self.assertEqual(self.run_setup(True)["status"], "verified_copy")
        self.assertEqual((other / "SKILL.md").read_text(), "untouched")
        self.assertEqual((self.target / "loopseed" / "SKILL.md").read_text(), "# newer\n")

    def test_modified_or_unowned_tree_blocks_entire_update(self):
        self.run_setup(True)
        self.edit_source()
        local = self.target / "loopseed-sharpen" / "local.txt"
        local.write_text("keep me", encoding="utf-8")
        original = (self.target / "loopseed" / "SKILL.md").read_bytes()
        self.assertEqual(self.run_setup(True)["status"], "conflict")
        self.assertEqual(local.read_text(), "keep me")
        self.assertEqual((self.target / "loopseed" / "SKILL.md").read_bytes(), original)
        (self.target / tool.RECEIPT).unlink()
        self.assertEqual(self.run_setup(True)["status"], "conflict")

    def test_identical_manual_copy_can_be_adopted_explicitly(self):
        for name in tool.SKILLS:
            dest = self.target / name
            dest.mkdir(parents=True)
            (dest / "SKILL.md").write_bytes((self.source / "skills" / name / "SKILL.md").read_bytes())
        self.assertTrue(all(x["action"] == "current" for x in self.run_setup()["skills"]))
        self.assertFalse((self.target / tool.RECEIPT).exists())
        self.assertEqual(self.run_setup(True)["status"], "verified_copy")
        self.assertTrue((self.target / tool.RECEIPT).exists())

    def test_incomplete_package_and_invalid_receipt_fail_closed(self):
        (self.source / "skills" / "loopseed" / "SKILL.md").unlink()
        with self.assertRaises(tool.SetupError):
            self.run_setup(True)
        self.assertFalse(self.target.exists())
        self.edit_source()
        self.run_setup(True)
        (self.target / tool.RECEIPT).write_text("{}", encoding="utf-8")
        with self.assertRaises(tool.SetupError):
            self.run_setup(True)

    def test_unsafe_paths_and_locked_install_do_not_write(self):
        for rel in ("../outside", ".", ".git/skills", ".loopseed/skills", str(self.root / "outside")):
            with self.subTest(rel=rel), self.assertRaises(tool.SetupError):
                tool.setup(self.source, self.project, rel, True)
        self.assertFalse(self.target.exists())
        self.target.mkdir(parents=True)
        (self.target / tool.LOCK).mkdir()
        with self.assertRaises(tool.SetupError):
            self.run_setup(True)
        self.assertFalse((self.target / "loopseed").exists())

    def test_orphaned_stage_and_unexpected_cache_content_block_setup(self):
        self.target.mkdir(parents=True)
        stage = self.target / ".loopseed-stage-interrupted"
        stage.mkdir()
        with self.assertRaises(tool.SetupError):
            self.run_setup(True)
        self.assertTrue(stage.is_dir())
        stage.rmdir()
        self.run_setup(True)
        cache = self.target / "loopseed" / "__pycache__"
        cache.mkdir()
        data = cache / "notes.txt"
        data.write_text("local data", encoding="utf-8")
        with self.assertRaises(tool.SetupError):
            self.run_setup(True)
        self.assertEqual(data.read_text(), "local data")

    def test_linked_destination_is_rejected(self):
        outside = self.root / "outside"
        outside.mkdir()
        try:
            (self.project / ".agents").symlink_to(outside, target_is_directory=True)
        except OSError:
            self.skipTest("symlinks unavailable")
        with self.assertRaises(tool.SetupError):
            self.run_setup(True)
        self.assertEqual(list(outside.iterdir()), [])

    def test_failed_apply_restores_previous_trees_and_receipt(self):
        self.run_setup(True)
        names = tool.SKILLS[:2]
        original = {n: tool.fingerprint(self.target / n) for n in names}
        receipt = (self.target / tool.RECEIPT).read_bytes()
        for name in names:
            self.edit_source(name)
        replace = tool.os.replace

        def fail_second(src, dst):
            if Path(src).parent.name == "candidates" and Path(dst) == self.target / names[1]:
                raise OSError("injected rename failure")
            return replace(src, dst)

        with patch.object(tool.os, "replace", side_effect=fail_second):
            with self.assertRaises(OSError):
                self.run_setup(True)
        self.assertEqual({n: tool.fingerprint(self.target / n) for n in names}, original)
        self.assertEqual((self.target / tool.RECEIPT).read_bytes(), receipt)
        self.assertFalse((self.target / tool.LOCK).exists())
        self.assertEqual(list(self.target.glob(".loopseed-stage-*")), [])

    def test_installed_game_polish_is_reachable_and_self_contained(self):
        report = tool.setup(ROOT, self.project, self.relative, apply=True)
        self.assertEqual(report["status"], "verified_copy")
        installed = self.target / "loopseed"
        core = installed / "SKILL.md"
        method = installed / "references" / "cognitive-primitives.md"
        game = method.with_name("game-polish.md")

        def local_links(page):
            links = set()
            for href in re.findall(r"\[[^\]]+\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                path = href.partition("#")[0]
                if not path or "://" in path:
                    continue
                dest = (page.parent / path).resolve()
                self.assertTrue(dest.is_relative_to(self.target.resolve()), href)
                self.assertTrue(dest.is_file(), href)
                links.add(dest)
            return links

        self.assertIn(method.resolve(), local_links(core))
        self.assertIn(game.resolve(), local_links(method))
        self.assertIn(method.with_name("quality-methods.md").resolve(), local_links(game))

    def test_real_checkout_cli_copies_full_skill_package_to_custom_loader(self):
        command = [sys.executable, str(ROOT / "tools/loopseed_setup.py"),
                   "--project", str(self.project), "--skills-dir", ".custom/skills"]
        plan = json.loads(subprocess.check_output(command, text=True))
        self.assertEqual(plan["status"], "planned")
        report = json.loads(subprocess.check_output(command + ["--apply"], text=True))
        self.assertEqual(report["status"], "verified_copy")
        for name in tool.SKILLS:
            self.assertEqual(tool.fingerprint(ROOT / "skills" / name),
                             tool.fingerprint(self.project / ".custom/skills" / name))
        installed = self.project / ".custom/skills/loopseed"
        self.assertEqual((installed / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())
        self.assertEqual((installed / "licenses/pstack-MIT.txt").read_bytes(),
                         (ROOT / "licenses/pstack-MIT.txt").read_bytes())
        report = json.loads(subprocess.check_output(
            [sys.executable, str(installed / "scripts/loopseed_relay.py"),
             "status", "--root", str(self.project)], text=True))
        self.assertEqual(report["status"], "NONE")


if __name__ == "__main__":
    unittest.main()
