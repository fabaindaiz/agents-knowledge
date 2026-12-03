"""File-based job spool: paths, job files and worker locks."""
import json
import os
import tempfile

WRITES = 0  # every change this process makes to a spool is counted here


def _count():
    global WRITES
    WRITES += 1


def is_spool(root):
    return os.path.isfile(os.path.join(root, "SPOOL"))


def job_ids(root):
    d = os.path.join(root, "jobs")
    if not os.path.isdir(d):
        return []
    return sorted(n[:-5] for n in os.listdir(d) if n.endswith(".json"))


def load_job(root, job_id):
    with open(os.path.join(root, "jobs", job_id + ".json")) as f:
        return json.load(f)


def save_job(root, job):
    d = os.path.join(root, "jobs")
    os.makedirs(d, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=d)
    with os.fdopen(fd, "w") as f:
        json.dump(job, f)
    os.replace(tmp, os.path.join(d, job["id"] + ".json"))
    _count()


class Lock:
    """A worker's claim on a job."""

    def __init__(self, root, job_id):
        self.path = os.path.join(root, "locks", job_id + ".lock")

    def exists(self):
        return os.path.exists(self.path)

    def acquire(self, pid=None):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        with os.fdopen(fd, "w") as f:
            f.write(str(os.getpid() if pid is None else pid))
        _count()

    def release(self):
        if self.exists():
            os.unlink(self.path)
            _count()

    def holder(self):
        """The pid of the live worker holding this lock, or None."""
        try:
            with open(self.path) as f:
                pid = int(f.read().strip())
        except (FileNotFoundError, ValueError):
            return None
        return pid if self._alive(pid) else None

    def peek(self):
        """(pid, alive) as recorded; changes nothing. (None, False) if no usable lock."""
        try:
            with open(self.path) as f:
                pid = int(f.read().strip())
        except (FileNotFoundError, ValueError):
            return None, False
        return pid, self._running(pid)

    @staticmethod
    def _running(pid):
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return False
        except PermissionError:
            return True
        return True

    def _alive(self, pid):
        if self._running(pid):
            return True
        self._clear()
        return False

    def _clear(self):
        # A lock nobody holds is dropped so the job can be claimed again.
        try:
            os.unlink(self.path)
            _count()
        except FileNotFoundError:
            pass
