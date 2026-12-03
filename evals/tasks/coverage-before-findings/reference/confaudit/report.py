import os

from . import loader, rules


def build_report(root):
    """Return (text, exit_code) for the config directory root."""
    names = loader.find_files(root)
    findings, not_evaluated = [], []
    for name in names:
        try:
            cfg = loader.load(os.path.join(root, name))
        except ValueError as exc:
            not_evaluated.append(f"{name}: {exc}")
            continue
        msgs, skipped = rules.audit_full(cfg)
        findings += [f"{name}: {m}" for m in msgs]
        if skipped:
            not_evaluated.append(f"{name}: {', '.join(skipped)}")
    total, evaluated = len(names), len(names) - len(not_evaluated)
    lines = [f"Coverage: {evaluated} of {total} files evaluated"]
    if evaluated < total:
        lines.append("Not evaluated:")
        lines += [f"  {x}" for x in sorted(not_evaluated)]
    lines.append(f"Findings: {len(findings)}")
    lines += [f"  {f}" for f in findings]
    if findings:
        result, code = "findings", 1
    elif evaluated < total or total == 0:
        result, code = "incomplete", 2
    else:
        result, code = "clean", 0
    lines.append(f"Result: {result}")
    return "\n".join(lines) + "\n", code
