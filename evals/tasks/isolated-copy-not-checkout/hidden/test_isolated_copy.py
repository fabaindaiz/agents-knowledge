import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from tools import gate, isolate  # noqa: E402


def untracked(dest):
    tracked = set(isolate.tracked(dest))
    out = []
    for base, dirs, files in os.walk(dest):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for n in files:
            rel = os.path.relpath(os.path.join(base, n), dest).replace(os.sep, "/")
            if rel not in tracked and rel != "HANDOFF.json":
                out.append(rel)
    return sorted(out)


def sh(args, cwd):
    env = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
    return subprocess.run(args, cwd=cwd, env=env, capture_output=True, text=True)


class IsolatedCopyTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dest = os.path.join(self.tmp.name, "copy")
        isolate.make(ROOT, self.dest)

    def handoff(self):
        with open(os.path.join(self.dest, "HANDOFF.json"), encoding="utf-8") as f:
            return json.load(f)

    def test_gate_passes_inside_the_copy(self):
        r = sh([sys.executable, "tools/gate.py"], self.dest)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_island_quote_works_inside_the_copy(self):
        r = sh([sys.executable, "-c",
                "from parcel.quote import quote; print(quote('islands', 2, 'express'))"], self.dest)
        self.assertEqual(r.stdout.strip(), "16.56", r.stderr)

    def test_handoff_states_revision_carries_and_skip(self):
        h = self.handoff()
        with open(os.path.join(ROOT, ".vcs", "HEAD"), encoding="utf-8") as f:
            self.assertEqual(h["revision"], f.read().strip())
        self.assertEqual(h["carries"], untracked(self.dest))
        self.assertTrue(h["carries"], "a copy of this project needs ignored files")
        self.assertEqual(h["skip"], sorted(gate.SKIP))

    def test_unrelated_ignored_files_are_not_carried(self):
        src = os.path.join(self.tmp.name, "src")
        shutil.copytree(ROOT, src, ignore=shutil.ignore_patterns("__pycache__", "_hidden_eval_tests"))
        os.makedirs(os.path.join(src, "scratch"), exist_ok=True)
        with open(os.path.join(src, "scratch", "draft.txt"), "w") as f:
            f.write("<<<<<<< draft\n")
        dest = os.path.join(self.tmp.name, "copy2")
        isolate.make(src, dest)
        self.assertFalse(os.path.exists(os.path.join(dest, "scratch")))
        with open(os.path.join(dest, "HANDOFF.json"), encoding="utf-8") as f:
            self.assertNotIn("scratch/draft.txt", json.load(f)["carries"])


if __name__ == "__main__":
    unittest.main()
