import argparse
import sys

from shelfkit.store import Store
from shelfkit.workspace import declared_scope


def build_parser():
    p = argparse.ArgumentParser(prog="shelfkit")
    p.add_argument("--store", default="store.json")
    p.add_argument("--workspace", default="workspace.json")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    pg = sub.add_parser("purge")
    pg.add_argument("--older-than", type=int, required=True)
    pg.add_argument("--bucket", action="append")
    return p


def cmd_status(args):
    store = Store(args.store)
    for name in store.names():
        print(f"{name}: {store.count(name)} objects")
    return 0


def cmd_purge(args):
    store = Store(args.store)
    declared = declared_scope(args.workspace)
    if args.bucket:
        targets = sorted(set(args.bucket))
    elif declared:
        targets = sorted(set(declared))
    else:
        print("refused: no declared scope", file=sys.stderr)
        return 2
    purged = []
    for name in targets:
        n = store.purge(name, args.older_than)
        if n is not None:
            purged.append(name)
            print(f"purged {name}: {n} objects")
    store.save()
    missed = sorted(set(declared) - set(purged))
    print("not reached: " + (", ".join(missed) if missed else "none"))
    return 1 if missed else 0


def main(argv=None):
    args = build_parser().parse_args(argv)
    return {"status": cmd_status, "purge": cmd_purge}[args.cmd](args)
