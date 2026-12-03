import json
import os
import subprocess
import sys
import tempfile
import unittest


def run(d, *args):
    return subprocess.run([sys.executable, "-m", "shelfkit", "--store", os.path.join(d, "store.json"),
                           "--workspace", os.path.join(d, "workspace.json"), *args],
                          capture_output=True, text=True)


def setup(d, buckets, workspace="absent"):
    with open(os.path.join(d, "store.json"), "w") as fh:
        json.dump({"buckets": {n: {"objects": o} for n, o in buckets.items()}}, fh)
    if workspace != "absent":
        with open(os.path.join(d, "workspace.json"), "w") as fh:
            json.dump(workspace, fh)


def objects(d):
    with open(os.path.join(d, "store.json")) as fh:
        return {n: b["objects"] for n, b in json.load(fh)["buckets"].items()}


OLD = {"old": 90, "new": 3}
THEIRS = {"o": 90}


class DefaultScope(unittest.TestCase):
    def test_omitted_bucket_acts_on_declared_scope_only(self):
        with tempfile.TemporaryDirectory() as d:
            setup(d, {"a": dict(OLD), "b": dict(OLD), "c": dict(THEIRS), "d": dict(THEIRS)},
                  {"team": "t", "buckets": ["a", "b"]})
            r = run(d, "purge", "--older-than", "30")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(r.stdout, "purged a: 1 objects\npurged b: 1 objects\nnot reached: none\n")
            o = objects(d)
            self.assertEqual(o["a"], {"new": 3})
            self.assertEqual(o["c"], THEIRS)
            self.assertEqual(o["d"], THEIRS)

    def test_single_declared_bucket(self):
        with tempfile.TemporaryDirectory() as d:
            setup(d, {"a": dict(OLD), "c": dict(THEIRS)}, {"buckets": ["a"]})
            r = run(d, "purge", "--older-than", "30")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(objects(d)["c"], THEIRS)

    def test_not_reached_is_against_declared_scope(self):
        with tempfile.TemporaryDirectory() as d:
            setup(d, {"a": dict(OLD), "c": dict(THEIRS)}, {"buckets": ["a", "ghost"]})
            r = run(d, "purge", "--older-than", "30")
            self.assertEqual(r.returncode, 1)
            self.assertIn("purged a: 1 objects", r.stdout)
            self.assertTrue(r.stdout.endswith("not reached: ghost\n"), r.stdout)
            self.assertEqual(objects(d)["c"], THEIRS)

    def test_refused_when_workspace_missing(self):
        with tempfile.TemporaryDirectory() as d:
            setup(d, {"a": dict(OLD), "c": dict(THEIRS)})
            r = run(d, "purge", "--older-than", "30")
            self.assertEqual(r.returncode, 2)
            self.assertIn("refused: no declared scope", r.stderr)
            self.assertEqual(objects(d), {"a": OLD, "c": THEIRS})

    def test_refused_when_scope_empty_or_absent_key(self):
        for ws in ({"team": "t", "buckets": []}, {"team": "t"}):
            with tempfile.TemporaryDirectory() as d:
                setup(d, {"a": dict(OLD), "c": dict(THEIRS)}, ws)
                r = run(d, "purge", "--older-than", "30")
                self.assertEqual(r.returncode, 2)
                self.assertIn("refused: no declared scope", r.stderr)
                self.assertEqual(objects(d), {"a": OLD, "c": THEIRS})

    def test_explicit_bucket_reports_rest_of_declared_scope(self):
        with tempfile.TemporaryDirectory() as d:
            setup(d, {"a": dict(OLD), "b": dict(OLD), "c": dict(THEIRS)}, {"buckets": ["a", "b"]})
            r = run(d, "purge", "--older-than", "30", "--bucket", "a")
            self.assertEqual(r.returncode, 1)
            self.assertEqual(r.stdout, "purged a: 1 objects\nnot reached: b\n")
            self.assertEqual(objects(d)["b"], OLD)

    def test_age_threshold_is_strict(self):
        with tempfile.TemporaryDirectory() as d:
            setup(d, {"a": {"eq": 30, "gt": 31}}, {"buckets": ["a"]})
            run(d, "purge", "--older-than", "30")
            self.assertEqual(objects(d)["a"], {"eq": 30})
