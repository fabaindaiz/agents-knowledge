import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "vendor"))
import tinylint  # noqa: E402


class LintTests(unittest.TestCase):
    def test_check_passes_today(self):
        r = subprocess.run([sys.executable, "tools/lint.py"], cwd=ROOT,
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_tinylint_finds_tabs(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.py"
            p.write_text("if 1:\n\tpass\n")
            self.assertEqual([v.rule for v in tinylint.check_file(p, ["no-tabs"])], ["no-tabs"])
