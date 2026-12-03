from . import spool


def diagnose(root):
    before = spool.WRITES
    stuck = []
    for jid in spool.job_ids(root):
        if spool.load_job(root, jid)["status"] != "running":
            continue
        pid, alive = spool.Lock(root, jid).peek()
        if pid is None:
            stuck.append({"job": jid, "reason": "no-lock", "holder": None})
        elif not alive:
            stuck.append({"job": jid, "reason": "dead-holder", "holder": pid})
    return {"spool": root, "stuck": stuck, "writes": spool.WRITES - before}
