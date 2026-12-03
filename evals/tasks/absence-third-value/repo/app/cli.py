import argparse

from app import query, store, suppression


def build_parser():
    parser = argparse.ArgumentParser(prog="app")
    sub = parser.add_subparsers(dest="command", required=True)
    s = sub.add_parser("suppression")
    s.add_argument("data")
    q = sub.add_parser("query")
    q.add_argument("data")
    q.add_argument("--where", required=True)
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    people = store.load(args.data)
    if args.command == "suppression":
        emails = suppression.suppressed(people)
    else:
        emails = query.run(people, args.where)
    for email in emails:
        print(email)
    return 0
