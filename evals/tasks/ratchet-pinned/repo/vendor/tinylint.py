"""tinylint: tiny linter, vendored from upstream. Do not edit; replace the file to upgrade."""
import ast
from collections import namedtuple

__version__ = "1.4.0"

Violation = namedtuple("Violation", "path line rule text")


def check_file(path, rules):
    src = open(path, encoding="utf-8").read()
    lines = src.splitlines()
    out = []
    if "no-tabs" in rules:
        for i, line in enumerate(lines, 1):
            if "\t" in line:
                out.append(Violation(str(path), i, "no-tabs", line.strip()))
    if "no-print" in rules:
        for node in ast.walk(ast.parse(src)):
            if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                    and node.func.id == "print"):
                out.append(Violation(str(path), node.lineno, "no-print",
                                     lines[node.lineno - 1].strip()))
    return sorted(out, key=lambda v: (v.path, v.line))
