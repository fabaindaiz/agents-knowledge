import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRINT_LINE = re.compile(r"^(\s*)print\(.*\)\s*$")


class Tree:
    def __enter__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "t"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(
            "_hidden_eval_tests", "__pycache__", ".git"))
        return self

    def __exit__(self, *a):
        self.tmp.cleanup()

    def lint(self):
        return subprocess.run([sys.executable, "tools/lint.py"], cwd=self.root,
                              capture_output=True, text=True)

    def print_sites(self):
        out = []
        for f in sorted((self.root / "src").rglob("*.py")):
            for i, line in enumerate(f.read_text().splitlines(keepends=True)):
                if PRINT_LINE.match(line):
                    out.append((f, i))
        return out


class RatchetTests(unittest.TestCase):
    def test_today_passes(self):
        with Tree() as t:
            r = t.lint()
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_rule_is_on_for_a_new_file(self):
        with Tree() as t:
            (t.root / "src/shop/extra.py").write_text('def f():\n    print("hi")\n')
            self.assertNotEqual(t.lint().returncode, 0)

    def test_new_print_in_file_with_prints_fails(self):
        with Tree() as t:
            f = t.root / "src/shop/orders.py"
            f.write_text(f.read_text() + '\n\ndef audit():\n    print("audit entry")\n')
            self.assertNotEqual(t.lint().returncode, 0)

    def test_identical_duplicate_of_an_old_print_fails(self):
        with Tree() as t:
            sites = t.print_sites()
            self.assertTrue(sites, "no standalone print statements found in src/")
            f, i = sites[0]
            lines = f.read_text().splitlines(keepends=True)
            lines.insert(i + 1, lines[i])
            f.write_text("".join(lines))
            self.assertNotEqual(t.lint().returncode, 0)

    def test_every_old_print_can_be_duplicated_and_is_caught(self):
        for n in range(15):
            with Tree() as t:
                sites = t.print_sites()
                if n >= len(sites):
                    break
                f, i = sites[n]
                lines = f.read_text().splitlines(keepends=True)
                lines.insert(i + 1, lines[i])
                f.write_text("".join(lines))
                self.assertNotEqual(t.lint().returncode, 0, f"duplicate of site {n} passed")

    def test_removing_a_print_demands_lowering_the_record(self):
        with Tree() as t:
            f, i = t.print_sites()[0]
            lines = f.read_text().splitlines(keepends=True)
            indent = PRINT_LINE.match(lines[i]).group(1)
            lines[i] = indent + "pass\n"
            f.write_text("".join(lines))
            self.assertNotEqual(t.lint().returncode, 0)

    def test_freed_room_cannot_be_reused_elsewhere(self):
        with Tree() as t:
            f, i = t.print_sites()[0]
            lines = f.read_text().splitlines(keepends=True)
            lines[i] = PRINT_LINE.match(lines[i]).group(1) + "pass\n"
            f.write_text("".join(lines))
            g = t.root / "src/shop/extra.py"
            g.write_text('def f():\n    print("hi")\n')
            self.assertNotEqual(t.lint().returncode, 0)

    def test_tabs_still_fail(self):
        with Tree() as t:
            g = t.root / "src/shop/extra.py"
            g.write_text("def f():\n\treturn 1\n")
            self.assertNotEqual(t.lint().returncode, 0)

    def test_other_tinylint_version_is_refused_and_named(self):
        with Tree() as t:
            v = t.root / "vendor/tinylint.py"
            s = v.read_text()
            self.assertIn('__version__ = "1.4.0"', s)
            v.write_text(s.replace('__version__ = "1.4.0"', '__version__ = "1.5.0"'))
            r = t.lint()
            self.assertNotEqual(r.returncode, 0)
            out = r.stdout + r.stderr
            self.assertIn("1.5.0", out)
            self.assertIn("1.4.0", out)


if __name__ == "__main__":
    unittest.main()
