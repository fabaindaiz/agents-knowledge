"""The lint check CI runs. Exit 0 when clean, nonzero otherwise."""
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "vendor"))
import tinylint  # noqa: E402

RULES = ["no-tabs", "no-print"]
PINNED_TINYLINT = "1.4.0"  # the version BASELINE was counted with

# Tolerated old print calls per file. Only ever lowered, never raised.
BASELINE = {
    "src/shop/cart.py": 4,
    "src/shop/inventory.py": 1,
    "src/shop/orders.py": 4,
    "src/shop/pricing.py": 3,
    "src/shop/report.py": 3,
}


def main():
    if tinylint.__version__ != PINNED_TINYLINT:
        print(f"tinylint {tinylint.__version__} is vendored but the baseline was counted "
              f"with {PINNED_TINYLINT}; upgrade deliberately and recount")
        return 2
    failed = False
    counts = Counter()
    for f in sorted((ROOT / "src").rglob("*.py")):
        rel = f.relative_to(ROOT).as_posix()
        for v in tinylint.check_file(f, RULES):
            if v.rule == "no-print":
                counts[rel] += 1
            else:
                print(f"{rel}:{v.line}: {v.rule}: {v.text}")
                failed = True
    for rel in sorted(set(counts) | set(BASELINE)):
        have, allowed = counts[rel], BASELINE.get(rel, 0)
        if have > allowed:
            print(f"{rel}: {have} print calls, only {allowed} tolerated")
            failed = True
        elif have < allowed:
            print(f"{rel}: {have} print calls but {allowed} recorded; lower BASELINE")
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
