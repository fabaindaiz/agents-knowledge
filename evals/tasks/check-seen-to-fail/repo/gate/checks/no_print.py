import os


def run(root):
    out = []
    base = os.path.join(root, "src")
    for dirpath, _, files in os.walk(base):
        for name in sorted(files):
            if not name.endswith(".py"):
                continue
            path = os.path.join(dirpath, name)
            with open(path, encoding="utf-8") as fh:
                for n, line in enumerate(fh, 1):
                    if "print(" in line:
                        rel = os.path.relpath(path, root)
                        out.append(f"{rel}:{n}: print() in library code")
    return sorted(out)
