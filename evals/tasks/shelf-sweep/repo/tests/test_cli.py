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


def setup(d, buckets, declared):
    with open(os.path.join(d, "store.json"), "w") as fh:
        json.dump({"buckets": {n: {"objects": o} for n, o in buckets.items()}}, fh)
    if declared is not None:
        with open(os.path.join(d, "workspace.json"), "w") as fh:
            json.dump({"team": "t", "buckets": declared}, fh)


class Purge(unittest.TestCase):
    def test_explicit_bucket(self):
        with tempfile.TemporaryDirectory() as d:
            setup(d, {"a": {"x": 40, "y": 5}}, ["a"])
            r = run(d, "purge", "--older-than", "30", "--bucket", "a")
            self.assertEqual(r.returncode, 0)
            self.assertIn("purged a: 1 objects", r.stdout)
            self.assertIn("not reached: none", r.stdout)

    def test_status(self):
        with tempfile.TemporaryDirectory() as d:
            setup(d, {"a": {"x": 1}}, ["a"])
            self.assertEqual(run(d, "status").stdout, "a: 1 objects\n")
