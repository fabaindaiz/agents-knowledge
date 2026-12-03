import argparse

from relay.broker import Broker


def cmd_show(broker, args):
    print(f"{args.topic} -> {broker.route_for(args.topic)}")
    return 0


def main(argv):
    p = argparse.ArgumentParser(prog="relay")
    p.add_argument("--conf", required=True)
    sub = p.add_subparsers(dest="command", required=True)
    s = sub.add_parser("show")
    s.add_argument("topic")
    s.set_defaults(fn=cmd_show)
    args = p.parse_args(argv)
    return args.fn(Broker(args.conf), args)
