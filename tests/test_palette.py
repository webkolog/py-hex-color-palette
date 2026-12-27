import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SCRIPT_PATH = ROOT_DIR / "py-hex-color-palette.py"


class TestHexColorPalette(unittest.TestCase):
    def test_script_runs_and_prints_five_entries(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT_PATH)],
            capture_output=True,
            text=True,
            check=True,
        )
        lines = [line for line in result.stdout.splitlines() if line.strip()]
        self.assertEqual(len(lines), 5)

        for line in lines:
            match = re.search(r"#[0-9A-F]{6}(light|dark)", line)
            self.assertIsNotNone(match, f"Unexpected output line: {line!r}")

    def test_ansi_reset_escape_present(self):
        content = SCRIPT_PATH.read_text(encoding="utf-8")
        self.assertIn("\\033[48;2;", content)
        self.assertIn("\\033[0m", content)


if __name__ == "__main__":
    unittest.main()
