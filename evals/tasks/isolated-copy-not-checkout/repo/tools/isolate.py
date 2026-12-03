"""Make an isolated copy of the project from the tracked files."""
import os
import shutil
import sys


def tracked(src):
    with open(os.path.join(src, ".vcs", "tracked.txt"), encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def make(src, dest):
    """Copy every tracked file of src into dest and return dest."""
    for rel in tracked(src):
        target = os.path.join(dest, rel)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        shutil.copy2(os.path.join(src, rel), target)
    return dest


if __name__ == "__main__":
    make(sys.argv[1], sys.argv[2])
