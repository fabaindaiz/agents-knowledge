import os

from . import loader, rules


def build_report(root):
    """Return (text, exit_code) for the config directory root."""
    findings = []
    for name in loader.find_files(root):
        try:
            cfg = loader.load(os.path.join(root, name))
        except ValueError:
            continue
        for msg in rules.audit(cfg):
            findings.append(f"{name}: {msg}")
    lines = [f"Findings: {len(findings)}"]
    lines += [f"  {f}" for f in findings]
    lines.append("Result: findings" if findings else "Result: clean")
    return "\n".join(lines) + "\n", 1 if findings else 0
