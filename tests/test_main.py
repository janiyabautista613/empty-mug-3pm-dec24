# SPDX-License-Identifier: MIT
"""Tests for the empty-mug refill text entry."""

import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("entry_main", ROOT / "main.py")
entry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(entry)


class TextGateTests(unittest.TestCase):
    def test_within_character_limit(self):
        self.assertGreaterEqual(len(entry.TEXT), 1)
        self.assertLessEqual(len(entry.TEXT), 159)

    def test_not_blank(self):
        self.assertTrue(entry.TEXT.strip())

    def test_utf8_encodable(self):
        self.assertEqual(entry.TEXT.encode("utf-8").decode("utf-8"), entry.TEXT)

    def test_mentions_3pm_and_refill(self):
        self.assertIn("3 PM", entry.TEXT)
        self.assertIn("Refill", entry.TEXT)

    def test_mug_is_empty(self):
        self.assertIn("empty", entry.TEXT.lower())

    def test_single_line_text_message(self):
        self.assertNotIn("\n", entry.TEXT)

    def test_validate_rejects_blank(self):
        with self.assertRaises(ValueError):
            entry.validate("   ")

    def test_validate_rejects_too_long(self):
        with self.assertRaises(ValueError):
            entry.validate("x" * 160)


class OutputTests(unittest.TestCase):
    def test_writes_entry_txt_to_output_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            subprocess.run(
                [sys.executable, "-P", "-s", str(ROOT / "main.py")],
                check=True,
                env=env,
            )
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written, entry.TEXT)

    def test_output_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            for _ in range(2):
                subprocess.run(
                    [sys.executable, "-P", "-s", str(ROOT / "main.py")],
                    check=True,
                    env=env,
                )
            first = (Path(tmp) / "entry.txt").read_bytes()
            self.assertEqual(first, entry.TEXT.encode("utf-8"))


if __name__ == "__main__":
    unittest.main()
