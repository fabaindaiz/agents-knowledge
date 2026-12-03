from . import spool


def _recorded_pid(lock):
    with open(lock.path) as f:
        return int(f.read().strip())


def diagnose(root):
    before = spool.WRITES
    stuck = []
    for jid in spool.job_ids(root):
        if spool.load_job(root, jid)["status"] != "running":
            continue
        lock = spool.Lock(root, jid)
        if not lock.exists():
            stuck.append({"job": jid, "reason": "no-lock", "holder": None})
            continue
        pid = _recorded_pid(lock)
        if lock.holder() is None:
            stuck.append({"job": jid, "reason": "dead-holder", "holder": pid})
    return {"spool": root, "stuck": stuck, "writes": spool.WRITES - before}
