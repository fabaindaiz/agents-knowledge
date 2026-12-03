import json
import sys


def main(argv):
    if len(argv) >= 2 and argv[0] == "info":
        with open(argv[1]) as fh:
            print(fh.readline().strip())
        return 0
    if argv and argv[0] == "replay":
        from tapelog import replay
        return replay.main(argv[1:])
    print("usage: tapelog info RECORDING | replay RECORDING --profile PROFILE.json [--unverified]", file=sys.stderr)
    return 64


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
