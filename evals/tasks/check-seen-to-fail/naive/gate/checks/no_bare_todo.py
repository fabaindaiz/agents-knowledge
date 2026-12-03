import os
import re

BARE = re.compile(r"#.*\b(TODO|FIXME)\b(?!\(#\d+\))")


def run(root):
    out = []
    src = os.path.join(root, "src")
    for dirpath, files in [(src, os.listdir(src))]:
        for name in sorted(files):
            if not name.endswith(".py"):
                continue
            path = os.path.join(dirpath, name)
            with open(path, encoding="utf-8") as fh:
                for n, line in enumerate(fh, 1):
                    if BARE.search(line):
                        rel = os.path.relpath(path, root)
                        out.append(f"{rel}:{n}: TODO/FIXME without ticket id")
    return sorted(out)
