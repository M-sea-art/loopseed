import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/loopseed/scripts"))
from one_shotted_io import append_jsonl, read_jsonl


class JsonlIOTests(unittest.TestCase):
    def test_unicode_line_separators_are_part_of_json_values(self):
        rows = [
            {"id": "one", "summary": "text\u0085next\u2028line\u2029paragraph"},
            {"id": "two", "summary": "ordinary text"},
        ]
        with tempfile.TemporaryDirectory() as temp:
            ledger = Path(temp) / "evidence.jsonl"
            for row in rows:
                append_jsonl(ledger, row)

            values, errors = read_jsonl(ledger)
            self.assertEqual(errors, [])
            self.assertEqual(values, rows)

    def test_bad_row_reports_physical_line_and_skips_blank_lines(self):
        with tempfile.TemporaryDirectory() as temp:
            ledger = Path(temp) / "evidence.jsonl"
            ledger.write_bytes(b'{"id":"one"}\r\n\r\nnot json\r\n{"id":"two"}\r\n')

            values, errors = read_jsonl(ledger)
            self.assertEqual(values, [{"id": "one"}, {"id": "two"}])
            self.assertEqual(len(errors), 1)
            self.assertIn(":3: invalid JSON", errors[0])


if __name__ == "__main__":
    unittest.main()
