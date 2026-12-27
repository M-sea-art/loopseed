from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import verify_usage_guide_version as check


class UsageGuideVersionTests(unittest.TestCase):
    version = 'loopseed_version: "1.2.3"'
    policy = 'update_policy: "required-on-every-version-upgrade"'

    def check_guide(self, contents: str) -> int:
        with tempfile.TemporaryDirectory() as directory:
            plugin = Path(directory) / "plugin.json"
            guide = Path(directory) / "guide.md"
            plugin.write_text('{"version": "1.2.3"}', encoding="utf-8")
            guide.write_text(contents, encoding="utf-8")
            with patch.object(check, "PLUGIN", plugin), patch.object(check, "GUIDE", guide):
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    return check.main()

    def test_valid_header_with_examples_in_body(self):
        self.assertEqual(self.check_guide(
            f'---\n{self.version}\n{self.policy}\n---\n\nloopseed_version: "0.9.0"\n'
        ), 0)

    def test_example_cannot_replace_missing_version_or_policy(self):
        for field in (self.version, self.policy):
            with self.subTest(field=field):
                self.assertEqual(self.check_guide(
                    f"---\n{field}\n---\n\n```yaml\n{self.version}\n{self.policy}\n```\n"
                ), 1)

    def test_unclosed_header_is_invalid(self):
        self.assertEqual(self.check_guide(f"---\n{self.version}\n{self.policy}\n"), 1)
