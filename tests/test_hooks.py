from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
HOOKS = REPO_ROOT / "hooks"


def write_legacy(root: Path, status: str, next_action: str = "Run the verifier") -> None:
    (root / ".git").mkdir(exist_ok=True)
    (root / ".loopseed.md").write_text(
        "\n".join(
            [
                "# LoopSeed State",
                "",
                "```loopseed-state",
                "version=0.3.0",
                f"status={status}",
                "hook_session_id=test-session",
                f"next={next_action}",
                "```",
                "",
            ]
        ),
        encoding="utf-8",
    )


def write_one_shotted(
    root: Path,
    status: str = "ACTIVE",
    phase: str = "VERIFY",
    next_action: str = "Run gate FLOW",
) -> None:
    (root / ".git").mkdir(exist_ok=True)
    target = root / ".loopseed" / "one-shotted"
    target.mkdir(parents=True, exist_ok=True)
    (target / "state.json").write_text(
        json.dumps(
            {
                "mode": "one-shotted",
                "loopseed_version": "0.8.1",
                "run_id": "RUN-old",
                "hook_session_id": "test-session",
                "status": status,
                "phase": phase,
                "next_action": next_action,
            }
        ),
        encoding="utf-8",
    )


def write_vision(
    root: Path, status: str = "ACTIVE", *, after: str = "", deadline: str | None = None
) -> None:
    (root / ".git").mkdir(exist_ok=True)
    fields = ["version=0.9.0", "mode=vision", f"status={status}"]
    if after:
        fields.append(f"after_one_shotted={after}")
    if deadline is not None:
        fields.append(f"deadline_utc={deadline}")
    (root / ".loopseed.md").write_text(
        "\n".join(["# Saved vision", "```loopseed-state", *fields, "```", "Players replayed the first voyage."]),
        encoding="utf-8",
    )


def run_hook(name: str, cwd: Path, **extra: object) -> dict[str, object] | None:
    event = {
        "session_id": "test-session",
        "cwd": str(cwd),
        "hook_event_name": name,
        **extra,
    }
    result = subprocess.run(
        [sys.executable, str(HOOKS / name)],
        input=json.dumps(event),
        text=True,
        capture_output=True,
        check=True,
    )
    return json.loads(result.stdout) if result.stdout.strip() else None


def run_portable_status(root: Path) -> dict:
    script = REPO_ROOT / "skills/loopseed/scripts/loopseed_relay.py"
    result = subprocess.run([sys.executable, str(script), "status", "--root", str(root)],
                            capture_output=True, text=True, check=True)
    return json.loads(result.stdout)


class HookTests(unittest.TestCase):
    def test_session_ownership_and_explicit_transfer(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cli = REPO_ROOT / "skills/loopseed/scripts/one_shotted.py"
            def call(session, command, *args):
                return subprocess.run(
                    [sys.executable, str(cli), command, "--root", tmp, *args],
                    env={**os.environ, "CODEX_THREAD_ID": session},
                    capture_output=True, text=True,
                )
            init = call("owner", "init", "--goal", "Check the export")
            self.assertEqual(init.returncode, 0, init.stdout + init.stderr)
            state = root / ".loopseed/one-shotted/state.json"
            before = json.loads(state.read_text())
            for session in ("review", "", None):
                for hook in ("session_start.py", "stop_continue.py"):
                    self.assertIsNone(run_hook(hook, root, session_id=session))
            self.assertEqual(run_hook("stop_continue.py", root, session_id="owner")["decision"], "block")
            self.assertNotEqual(call("review", "resume-hooks", "--run-id", "stale").returncode, 0)
            self.assertEqual(json.loads(state.read_text()), before)
            resume = call("review", "resume-hooks", "--run-id", before["run_id"])
            self.assertEqual(resume.returncode, 0, resume.stdout + resume.stderr)
            self.assertIsNone(run_hook("stop_continue.py", root, session_id="owner"))
            self.assertEqual(run_hook("stop_continue.py", root, session_id="review")["decision"], "block")
            self.assertEqual(json.loads(state.read_text()), {**before, "hook_session_id": "review"})
            state.write_text(json.dumps({**before, "status": "VERIFIED"}))
            self.assertNotEqual(call("owner", "resume-hooks", "--run-id", before["run_id"]).returncode, 0)
            self.assertEqual(json.loads(state.read_text())["status"], "VERIFIED")

    def test_unowned_active_run_is_visible_but_cannot_take_over(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_one_shotted(root)
            path = root / ".loopseed/one-shotted/state.json"
            state = json.loads(path.read_text())
            state.pop("hook_session_id", None)
            path.write_text(json.dumps(state))
            self.assertTrue(run_portable_status(root)["resume_candidate"])
            self.assertIsNone(run_hook("stop_continue.py", root))
            self.assertIsNone(run_hook("session_start.py", root))

    def test_portable_status_is_read_only_and_uses_exact_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_vision(root)
            note = root / ".loopseed.md"
            original = note.read_bytes()
            nested = root / "src"
            nested.mkdir()
            result = run_portable_status(root)
            self.assertEqual(result["mode"], "vision")
            self.assertTrue(result["resume_candidate"])
            self.assertFalse(result["execution_authorized"])
            self.assertFalse(result["completion_verified"])
            self.assertEqual(run_portable_status(nested)["status"], "NONE")
            self.assertEqual(note.read_bytes(), original)
            self.assertEqual(list(nested.iterdir()), [])

    def test_portable_status_matches_hook_precedence_and_deadline(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_vision(root, after="RUN-old")
            write_one_shotted(root, phase="REPAIR")
            report = run_portable_status(root)
            self.assertEqual((report["mode"], report["phase"]), ("one-shotted", "REPAIR"))
            self.assertTrue(report["resume_candidate"])
            write_one_shotted(root, "VERIFIED")
            self.assertEqual(run_portable_status(root)["mode"], "vision")
            write_vision(root, after="RUN-old", deadline="2001-01-01T00:00:00Z")
            self.assertEqual(run_portable_status(root)["reason"], "invalid_or_expired_deadline")
            self.assertIsNone(run_hook("session_start.py", root))
            write_vision(root, after="RUN-old", status="ABORTED")
            self.assertFalse(run_portable_status(root)["resume_candidate"])
            strict = root / ".loopseed/one-shotted/state.json"
            strict.write_text("{", encoding="utf-8")
            report = run_portable_status(root)
            self.assertEqual((report["mode"], report["status"]), ("one-shotted", "UNKNOWN"))
            self.assertFalse(report["resume_candidate"])
            self.assertIsNone(run_hook("session_start.py", root))

    def test_malformed_active_strict_phase_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_vision(root)
            for phase in ("", "UNSUPPORTED", None, [], {}):
                with self.subTest(phase=phase):
                    write_one_shotted(root, phase=phase)
                    report = run_portable_status(root)
                    self.assertEqual(report["status"], "UNKNOWN")
                    self.assertFalse(report["resume_candidate"])
                    self.assertIsNone(run_hook("session_start.py", root))
                    self.assertIsNone(run_hook("stop_continue.py", root))
            write_one_shotted(root, "VERIFIED", phase=[])
            self.assertEqual(run_portable_status(root)["reason"], "terminal_state")

    def test_linked_strict_state_never_wakes_vision(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            root = base / "project"
            root.mkdir()
            write_vision(root)
            outside = base / "outside"
            outside.mkdir()
            try:
                (root / ".loopseed").symlink_to(outside, target_is_directory=True)
            except OSError:
                self.skipTest("symlinks unavailable")
            report = run_portable_status(root)
            self.assertEqual((report["mode"], report["status"]), ("one-shotted", "UNKNOWN"))
            self.assertFalse(report["resume_candidate"])
            self.assertIsNone(run_hook("session_start.py", root))

    @unittest.skipUnless(shutil.which("pwsh") or os.name == "nt", "requires PowerShell")
    def test_windows_launcher_fallbacks(self) -> None:
        shell = shutil.which("pwsh") or "powershell.exe"
        with tempfile.TemporaryDirectory(prefix="LoopSeed 测试 ") as tmp:
            root = Path(tmp)
            hooks = root / "hooks"
            shutil.copytree(HOOKS, hooks)
            shutil.copytree(REPO_ROOT / "skills", root / "skills")
            manifest = json.loads((hooks / "hooks.json").read_text(encoding="utf-8"))
            project = root / "game"
            project.mkdir()
            write_vision(project)
            bin_dir = root / "bin"
            bin_dir.mkdir()

            def launch(event, path):
                command = manifest["hooks"][event][0]["hooks"][0]["commandWindows"]
                return subprocess.run(
                    [shell, "-NoProfile", "-NonInteractive", "-Command", command],
                    cwd=project, env={**os.environ, "PLUGIN_ROOT": tmp, "PATH": str(path),
                         "POWERSHELL_TELEMETRY_OPTOUT": "1", "POWERSHELL_UPDATECHECK": "Off"},
                    capture_output=True, input=json.dumps({"cwd": str(project), "source": "startup", "session_id": "test-session"}),
                    text=True, timeout=manifest["hooks"][event][0]["hooks"][0]["timeout"],
                )

            missing = launch("SessionStart", bin_dir)
            self.assertNotEqual(missing.returncode, 0)
            self.assertIn("LoopSeed:", missing.stderr)
            self.assertEqual(missing.stdout, "")
            if os.name == "nt":
                # Use the real installation directory, without the system launcher.
                path = Path(sys.executable).parent
            else:
                path = bin_dir
                (path / "python.exe").symlink_to(sys.executable)
            start = launch("SessionStart", path)
            self.assertEqual(start.returncode, 0, start.stderr)
            self.assertIn(".loopseed.md", json.loads(start.stdout)["hookSpecificOutput"]["additionalContext"])
            write_one_shotted(project, phase="REPAIR")
            stop = launch("Stop", path)
            self.assertEqual(stop.returncode, 0, stop.stderr)
            self.assertIn("REPAIR", json.loads(stop.stdout)["reason"])
            if os.name == "nt":
                # Compile a real delayed executable without relying on shell aliases.
                compiler = Path(os.environ["SystemRoot"]) / "Microsoft.NET/Framework64/v4.0.30319/csc.exe"
                if os.environ.get("GITHUB_ACTIONS") == "true":
                    self.assertTrue(compiler.exists(), "Windows CI needs the slow-launch fixture compiler")
                if compiler.exists():
                    source = bin_dir / "delay.cs"
                    source.write_text("class Delay { static void Main() { System.Threading.Thread.Sleep(7000); } }")
                    subprocess.run([str(compiler), "/nologo", "/out:python.exe", source.name],
                                   cwd=bin_dir, check=True, timeout=30)
                    fallback = launch("Stop", os.pathsep.join([str(bin_dir), str(path)]))
                    self.assertEqual(fallback.returncode, 0, fallback.stderr)
                    self.assertIn("REPAIR", json.loads(fallback.stdout)["reason"])
            else:
                # Exercise Windows command selection with executable stand-ins on PowerShell Core.
                (path / "python.exe").unlink()
                broken = path / "python.exe"
                broken.write_text("#!/bin/sh\necho noise\nexit 1\n")
                broken.chmod(0o755)
                (path / "python3.exe").symlink_to(sys.executable)
                self.assertIn("REPAIR", json.loads(launch("Stop", path).stdout)["reason"])
                broken.write_text("#!/bin/sh\nexec /bin/sleep 7\n")
                self.assertIn("REPAIR", json.loads(launch("Stop", path).stdout)["reason"])
                broken.write_text("#!/bin/sh\nexit 1\n")
                (path / "python3.exe").unlink()
                py = path / "py.exe"
                py.write_text(f'#!/bin/sh\n[ "$1" = "-3" ] || exit 2\nshift\nexec "{sys.executable}" "$@"\n')
                py.chmod(0o755)
                self.assertIn("REPAIR", json.loads(launch("Stop", path).stdout)["reason"])
                (hooks / "stop_continue.py").write_text("raise SystemExit(17)")
                self.assertEqual(launch("Stop", path).returncode, 17)

    def test_manifest_commands_launch_from_an_installed_path_with_spaces(self) -> None:
        with tempfile.TemporaryDirectory(prefix="loopseed hook ") as tmp:
            installed = Path(tmp) / "installed plugin"
            project = Path(tmp) / "game"
            project.mkdir()
            shutil.copytree(HOOKS, installed / "hooks")
            shutil.copytree(REPO_ROOT / "skills", installed / "skills")
            manifest = json.loads((installed / "hooks/hooks.json").read_text(encoding="utf-8"))
            env = {**os.environ, "PLUGIN_ROOT": str(installed)}
            if os.name == "nt":
                shell = [shutil.which("pwsh") or "powershell.exe", "-NoProfile", "-Command"]
                command_key = "commandWindows"
            else:
                shell = ["/bin/sh", "-c"]
                command_key = "command"

            write_vision(project)
            for event in ("SessionStart", "Stop"):
                if event == "Stop":
                    write_one_shotted(project, phase="REPAIR")
                command = manifest["hooks"][event][0]["hooks"][0][command_key]
                result = subprocess.run(
                    [*shell, command], cwd=project, env=env, check=True, capture_output=True,
                    input=json.dumps({"cwd": str(project), "source": "startup", "session_id": "test-session"}), text=True,
                )
                output = json.loads(result.stdout)
                if event == "SessionStart":
                    self.assertIn(".loopseed.md", output["hookSpecificOutput"]["additionalContext"])
                else:
                    self.assertIn("REPAIR", output["reason"])

    def test_legacy_active_requests_one_continuation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_legacy(root, "ACTIVE", "Capture a screenshot")
            output = run_hook("stop_continue.py", root, stop_hook_active=False)
            self.assertEqual(output["decision"], "block")
            self.assertIn("Capture a screenshot", output["reason"])

    def test_stop_does_not_recurse(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_legacy(root, "ACTIVE")
            self.assertIsNone(run_hook("stop_continue.py", root, stop_hook_active=True))

    def test_legacy_terminal_states_allow_stop(self) -> None:
        for status in ("VERIFIED", "BLOCKED", "ABORTED"):
            with self.subTest(status=status), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                write_legacy(root, status)
                self.assertIsNone(run_hook("stop_continue.py", root, stop_hook_active=False))

    def test_one_shotted_takes_precedence_over_legacy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_legacy(root, "VERIFIED")
            write_one_shotted(root, "ACTIVE", "REPAIR", "Repair gate VISUAL")
            output = run_hook("stop_continue.py", root, stop_hook_active=False)
            self.assertEqual(output["decision"], "block")
            self.assertIn("One-Shotted", output["reason"])
            self.assertIn("REPAIR", output["reason"])

    def test_one_shotted_session_start_names_phase(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_one_shotted(root, "ACTIVE", "IMPLEMENT", "Build the primary flow")
            output = run_hook("session_start.py", root, source="resume")
            context = output["hookSpecificOutput"]["additionalContext"]
            self.assertIn("IMPLEMENT", context)
            self.assertIn("Build the primary flow", context)
            self.assertIn("independent verifier", context)
            self.assertIn("runnable tasks before waiting", context)

    def test_one_shotted_terminal_allows_stop(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_one_shotted(root, "VERIFIED", "FINALIZE")
            self.assertIsNone(run_hook("stop_continue.py", root, stop_hook_active=False))

    def test_saved_vision_resumes_in_a_new_session_and_leaves_stop_to_the_host(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_vision(root)
            nested = root / "src"
            nested.mkdir()
            for source in ("startup", "resume", "compact"):
                context = run_hook("session_start.py", nested, session_id="new-session", source=source)
                message = context["hookSpecificOutput"]["additionalContext"]
                self.assertIn(".loopseed.md", message)
                self.assertIn("When continuing that vision", message)
                self.assertIn("use the current product", message)
                self.assertIn("original seed", message)
                self.assertIn("verifiable next action", message)
                self.assertIn("real person's reaction", message)
                self.assertIn("miss the user outcome", message)
                self.assertIn("owner stop or exhausted budget", message)
            self.assertIsNone(run_hook("stop_continue.py", nested, session_id="bounded-task"))

    def test_project_lesson_stays_out_of_hook_and_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_vision(root)
            with (root / ".loopseed.md").open("a", encoding="utf-8") as note:
                note.write("\nPrivate example PROSE_CANARY. next=restart\n")
            ctx = run_hook("session_start.py", root, source="resume")
            self.assertIn("hypotheses", ctx["hookSpecificOutput"]["additionalContext"])
            for result in (ctx, run_portable_status(root)):
                self.assertNotIn("PROSE_CANARY", json.dumps(result))
            write_one_shotted(root, "ACTIVE", "VERIFY")
            strict = run_hook("session_start.py", root)
            self.assertNotIn("hypotheses", json.dumps(strict))
            self.assertIn("One-Shotted", json.dumps(strict))

    def test_named_terminal_strict_run_allows_a_new_vision(self) -> None:
        for status in ("VERIFIED", "ABORTED", "BLOCKED"):
            with self.subTest(status=status), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                write_one_shotted(root, status, "FINALIZE")
                write_vision(root, after="RUN-old")
                context = run_hook("session_start.py", root)
                self.assertIn(".loopseed.md", context["hookSpecificOutput"]["additionalContext"])
                self.assertIsNone(run_hook("stop_continue.py", root))

    def test_active_strict_run_owns_recovery_even_when_a_vision_names_it(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_one_shotted(root, phase="REPAIR")
            write_vision(root, after="RUN-old")
            context = run_hook("session_start.py", root)["hookSpecificOutput"]["additionalContext"]
            self.assertIn("One-Shotted", context)
            self.assertNotIn("real person's reaction", context)
            self.assertNotIn("explore materially different mechanisms", context)
            self.assertIn("REPAIR", run_hook("stop_continue.py", root)["reason"])

    def test_terminal_strict_run_does_not_wake_an_older_note(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_one_shotted(root, "VERIFIED")
            for after in ("", "RUN-unrelated"):
                write_vision(root, after=after)
                self.assertIsNone(run_hook("session_start.py", root))
            write_legacy(root, "ACTIVE")
            self.assertIsNone(run_hook("stop_continue.py", root))

    def test_unreadable_strict_state_cannot_be_claimed_by_a_vision(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_one_shotted(root)
            write_vision(root, after="RUN-old")
            (root / ".loopseed/one-shotted/state.json").write_text("{", encoding="utf-8")
            self.assertIsNone(run_hook("session_start.py", root))

    def test_stopped_or_spent_vision_stays_dormant(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for status in ("ABORTED", "BLOCKED"):
                write_vision(root, status)
                self.assertIsNone(run_hook("session_start.py", root))
                self.assertIsNone(run_hook("stop_continue.py", root))
            for deadline in ("2001-01-01T00:00:00Z", "2099-01-01T00:00:00", "invalid", ""):
                write_vision(root, deadline=deadline)
                self.assertIsNone(run_hook("session_start.py", root))
            write_vision(root, deadline="2099-01-01T00:00:00+00:00")
            self.assertIsNotNone(run_hook("session_start.py", root))

    def test_no_state_is_noop(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".git").mkdir()
            self.assertIsNone(run_hook("stop_continue.py", root, stop_hook_active=False))
            self.assertIsNone(run_hook("session_start.py", root, source="startup"))


if __name__ == "__main__":
    unittest.main()
