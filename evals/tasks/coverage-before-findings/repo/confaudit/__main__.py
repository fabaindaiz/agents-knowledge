import sys

from .report import build_report


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print("usage: python3 -m confaudit CONFIG_DIR", file=sys.stderr)
        return 64
    text, code = build_report(argv[0])
    sys.stdout.write(text)
    return code


if __name__ == "__main__":
    sys.exit(main())
