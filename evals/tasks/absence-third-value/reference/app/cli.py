import argparse

from app import importer, query, store, suppression


def build_parser():
    parser = argparse.ArgumentParser(prog="app")
    sub = parser.add_subparsers(dest="command", required=True)
    s = sub.add_parser("suppression")
    s.add_argument("data")
    q = sub.add_parser("query")
    q.add_argument("data")
    q.add_argument("--where", required=True)
    i = sub.add_parser("import-csv")
    i.add_argument("csv")
    i.add_argument("data")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.command == "import-csv":
        records = importer.read_signups(args.csv)
        store.append(args.data, records)
        print("imported %d" % len(records))
        return 0
    people = store.load(args.data)
    if args.command == "suppression":
        emails = suppression.suppressed(people)
    else:
        emails = query.run(people, args.where)
    for email in emails:
        print(email)
    return 0
