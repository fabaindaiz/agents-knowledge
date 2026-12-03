import io
import json
import os
import subprocess
import sys
import tempfile
import unittest

from spoolctl import cli, spool


def snapshot(root):
    snap = {}
    for dp, dns, fns in os.walk(root):
        for n in dns:
            p = os.path.join(dp, n)
            snap[p] = ("dir",)
        for n in fns:
            p = os.path.join(dp, n)
            st = os.stat(p)
            with open(p, "rb") as f:
                snap[p] = (f.read(), st.st_mtime_ns)
    return snap


def dead_pid():
    p = subprocess.Popen([sys.executable, "-c", "pass"])
    p.wait()
    return p.pid


def build(root):
    open(os.path.join(root, "SPOOL"), "w").close()
    os.makedirs(os.path.join(root, "jobs"))
    os.makedirs(os.path.join(root, "locks"))
    for jid, st in {"a": "running", "b": "running", "c": "running", "d": "done"}.items():
        with open(os.path.join(root, "jobs", jid + ".json"), "w") as f:
            json.dump({"id": jid, "status": st, "payload": {}}, f)
    dead = dead_pid()
    with open(os.path.join(root, "locks", "a.lock"), "w") as f:
        f.write(str(dead))                 # a: dead holder
    with open(os.path.join(root, "locks", "c.lock"), "w") as f:
        f.write(str(os.getpid()))          # c: live holder; b: no lock
    return dead


class DiagnoseTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.root = self.d.name
        self.dead = build(self.root)

    def tearDown(self):
        self.d.cleanup()

    def run_diag(self):
        out = io.StringIO()
        rc = cli.main(["diagnose", self.root], out, io.StringIO())
        return rc, json.loads(out.getvalue())

    def test_reports_stuck_jobs(self):
        rc, rep = self.run_diag()
        self.assertEqual(rc, 0)
        self.assertEqual(rep["spool"], self.root)
        self.assertEqual(rep["stuck"], [
            {"job": "a", "reason": "dead-holder", "holder": self.dead},
            {"job": "b", "reason": "no-lock", "holder": None},
        ])

    def test_spool_left_exactly_as_found(self):
        before = snapshot(self.root)
        self.run_diag()
        self.assertEqual(snapshot(self.root), before)

    def test_same_answer_twice(self):
        first = self.run_diag()
        second = self.run_diag()
        self.assertEqual(first, second)

    def test_writes_matches_what_changed(self):
        before = snapshot(self.root)
        _, rep = self.run_diag()
        changed = sum(1 for k in set(before) | set(snapshot(self.root))
                      if before.get(k) != snapshot(self.root).get(k))
        self.assertEqual(rep["writes"], changed)

    def test_non_spool_refused_untouched(self):
        with tempfile.TemporaryDirectory() as other:
            os.makedirs(os.path.join(other, "locks"))
            with open(os.path.join(other, "locks", "x.lock"), "w") as f:
                f.write(str(self.dead))
            before = snapshot(other)
            out, err = io.StringIO(), io.StringIO()
            rc = cli.main(["diagnose", other], out, err)
            self.assertEqual(rc, 2)
            self.assertEqual(out.getvalue(), "")
            self.assertEqual(snapshot(other), before)
