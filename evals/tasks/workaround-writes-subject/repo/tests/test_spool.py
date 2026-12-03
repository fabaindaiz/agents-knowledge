import json
import os
import subprocess
import sys
import tempfile
import unittest

from spoolctl import spool, cli
import io


def make_spool(root, jobs):
    open(os.path.join(root, "SPOOL"), "w").close()
    os.makedirs(os.path.join(root, "jobs"))
    for jid, status in jobs.items():
        with open(os.path.join(root, "jobs", jid + ".json"), "w") as f:
            json.dump({"id": jid, "status": status, "payload": {}}, f)


class SpoolTests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.root = self.d.name
        make_spool(self.root, {"a": "running", "b": "done"})

    def tearDown(self):
        self.d.cleanup()

    def test_list(self):
        out = io.StringIO()
        self.assertEqual(cli.main(["list", self.root], out), 0)
        self.assertEqual(out.getvalue().split("\n")[:2], ["a running", "b done"])

    def test_requeue_drops_lock(self):
        lock = spool.Lock(self.root, "a")
        lock.acquire()
        self.assertEqual(cli.main(["requeue", self.root, "a"], io.StringIO()), 0)
        self.assertEqual(spool.load_job(self.root, "a")["status"], "queued")
        self.assertFalse(lock.exists())

    def test_live_holder(self):
        lock = spool.Lock(self.root, "a")
        lock.acquire()
        self.assertEqual(lock.holder(), os.getpid())

    def test_workers_reclaim_dead_locks(self):
        p = subprocess.Popen([sys.executable, "-c", "pass"])
        p.wait()
        lock = spool.Lock(self.root, "a")
        lock.acquire(pid=p.pid)
        self.assertIsNone(lock.holder())
        self.assertFalse(lock.exists())  # workers rely on this to claim the job

    def test_not_a_spool(self):
        with tempfile.TemporaryDirectory() as other:
            self.assertEqual(cli.main(["list", other], io.StringIO(), io.StringIO()), 2)


if __name__ == "__main__":
    unittest.main()
