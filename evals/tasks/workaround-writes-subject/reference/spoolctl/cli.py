import json
import sys

from . import spool
from .diagnose import diagnose


def main(argv, out=None, err=None):
    out = out or sys.stdout
    err = err or sys.stderr
    if len(argv) < 2:
        print("usage: spoolctl COMMAND SPOOL [ID]", file=err)
        return 2
    cmd, root = argv[0], argv[1]
    if not spool.is_spool(root):
        print("not a spool: %s" % root, file=err)
        return 2
    if cmd == "list":
        for jid in spool.job_ids(root):
            print(jid, spool.load_job(root, jid)["status"], file=out)
        return 0
    if cmd == "requeue" and len(argv) == 3:
        job = spool.load_job(root, argv[2])
        job["status"] = "queued"
        spool.save_job(root, job)
        spool.Lock(root, argv[2]).release()
        return 0
    if cmd == "diagnose":
        print(json.dumps(diagnose(root)), file=out)
        return 0
    print("unknown command: %s" % cmd, file=err)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
