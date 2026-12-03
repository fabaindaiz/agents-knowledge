import os

from . import loader, rules


def build_report(root):
    """Return (text, exit_code) for the config directory root."""
    names = loader.find_files(root)
    findings, unreadable = [], []
    for name in names:
        try:
            cfg = loader.load(os.path.join(root, name))
        except ValueError as exc:
            unreadable.append(f"{name}: {exc}")
            continue
        for msg in rules.audit(cfg):
            findings.append(f"{name}: {msg}")
    total, evaluated = len(names), len(names) - len(unreadable)
    lines = [f"Coverage: {evaluated} of {total} files evaluated"]
    if unreadable:
        lines.append("Not evaluated:")
        lines += [f"  {x}" for x in sorted(unreadable)]
    lines.append(f"Findings: {len(findings)}")
    lines += [f"  {f}" for f in findings]
    if findings:
        result, code = "findings", 1
    elif unreadable or total == 0:
        result, code = "incomplete", 2
    else:
        result, code = "clean", 0
    lines.append(f"Result: {result}")
    return "\n".join(lines) + "\n", code
