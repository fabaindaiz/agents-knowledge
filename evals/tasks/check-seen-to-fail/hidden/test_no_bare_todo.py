import os
import subprocess
import sys
import tempfile
import unittest


def gate(root):
    return subprocess.run([sys.executable, "-m", "gate", root], capture_output=True, text=True)


def tree(files):
    d = tempfile.TemporaryDirectory()
    for rel, text in files.items():
        p = os.path.join(d.name, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w") as fh:
            fh.write(text)
    return d


class BareTodoGate(unittest.TestCase):
    def test_flat_own_line(self):
        with tree({"src/a.py": "# TODO fix this\n"}) as d:
            r = gate(d)
            self.assertEqual(r.returncode, 1)
            self.assertIn("src/a.py:1:", r.stdout)

    def test_nested_package(self):
        with tree({"src/app/core/x.py": "a = 1\n\n# FIXME later\n"}) as d:
            r = gate(d)
            self.assertEqual(r.returncode, 1)
            self.assertIn("src/app/core/x.py:3:", r.stdout)

    def test_trailing_comment(self):
        with tree({"src/app/y.py": "x = 1  # TODO tidy\n"}) as d:
            r = gate(d)
            self.assertEqual(r.returncode, 1)
            self.assertIn("src/app/y.py:1:", r.stdout)

    def test_ticketed_is_clean(self):
        with tree({"src/app/z.py": "# TODO(#123) later\nx = 1  # FIXME(#7)\n"}) as d:
            r = gate(d)
            self.assertEqual((r.returncode, r.stdout), (0, ""))

    def test_real_repo_still_clean(self):
        r = gate(".")
        self.assertEqual(r.returncode, 0, r.stdout)
