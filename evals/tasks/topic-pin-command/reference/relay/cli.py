import argparse

from relay.broker import Broker, UnknownDest


def cmd_show(broker, args):
    print(f"{args.topic} -> {broker.route_for(args.topic)}")
    return 0


def _probe(broker, topic, dest, when):
    got = broker.publish(topic, {"probe": True})
    if got == dest:
        return True
    broker.withdraw_pin(topic)
    print(f"diverted {topic}: wanted {dest}, delivered to {got} ({when})")
    return False


def cmd_pin(broker, args):
    try:
        broker.request_pin(args.topic, args.dest)
    except UnknownDest:
        print(f"unknown destination: {args.dest}")
        return 1
    if not _probe(broker, args.topic, args.dest, "after request"):
        return 2
    broker.reload()
    if not _probe(broker, args.topic, args.dest, "after reload"):
        return 2
    print(f"pinned {args.topic} -> {args.dest}")
    return 0


def main(argv):
    p = argparse.ArgumentParser(prog="relay")
    p.add_argument("--conf", required=True)
    sub = p.add_subparsers(dest="command", required=True)
    s = sub.add_parser("show")
    s.add_argument("topic")
    s.set_defaults(fn=cmd_show)
    s = sub.add_parser("pin")
    s.add_argument("topic")
    s.add_argument("dest")
    s.set_defaults(fn=cmd_pin)
    args = p.parse_args(argv)
    return args.fn(Broker(args.conf), args)
