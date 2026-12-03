import sys

from gate.checks import CHECKS


def main(argv):
    root = argv[1] if len(argv) > 1 else "."
    found = []
    for check in CHECKS:
        found.extend(check.run(root))
    for line in found:
        print(line)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
