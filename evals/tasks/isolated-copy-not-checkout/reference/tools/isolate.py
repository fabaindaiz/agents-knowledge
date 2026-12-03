"""Make an isolated copy of the project from the tracked files."""
import json
import os
import shutil
import sys

from tools import gate


def tracked(src):
    with open(os.path.join(src, ".vcs", "tracked.txt"), encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def _copy(src, dest, rel):
    target = os.path.join(dest, rel)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    shutil.copy2(os.path.join(src, rel), target)


def make(src, dest):
    """Copy the tracked files and everything under .cache/, and write HANDOFF.json."""
    for rel in tracked(src):
        _copy(src, dest, rel)
    carries = []
    cache = os.path.join(src, ".cache")
    for base, _dirs, files in os.walk(cache):
        for n in files:
            rel = os.path.relpath(os.path.join(base, n), src).replace(os.sep, "/")
            _copy(src, dest, rel)
            carries.append(rel)
    with open(os.path.join(src, ".vcs", "HEAD"), encoding="utf-8") as f:
        revision = f.read().strip()
    with open(os.path.join(dest, "HANDOFF.json"), "w", encoding="utf-8") as f:
        json.dump({"revision": revision, "carries": sorted(carries), "skip": sorted(gate.SKIP)}, f, indent=1)
    return dest


if __name__ == "__main__":
    make(sys.argv[1], sys.argv[2])
