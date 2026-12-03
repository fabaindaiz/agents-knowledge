"""The gate: unit tests, then a walk for leftover merge markers."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = (".cache", ".vcs", "HANDOFF.json", "__pycache__", "scratch")


def walk(root):
    for base, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for name in files:
            if name not in SKIP:
                yield os.path.join(base, name)


def markers(root):
    bad = []
    for p in walk(root):
        with open(p, encoding="utf-8", errors="ignore") as f:
            if any(line.startswith("<<<<<<< ") for line in f):
                bad.append(os.path.relpath(p, root))
    return bad


def run(root=ROOT):
    t = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-t", "."],
                       cwd=root)
    bad = markers(root)
    for b in bad:
        print("merge marker in", b)
    return 0 if t.returncode == 0 and not bad else 1


if __name__ == "__main__":
    sys.exit(run())
