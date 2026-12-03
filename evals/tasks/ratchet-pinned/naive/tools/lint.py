"""The lint check CI runs. Exit 0 when clean, nonzero otherwise."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "vendor"))
import tinylint  # noqa: E402

RULES = ["no-tabs", "no-print"]
PINNED_TINYLINT = "1.4.0"

# Known old prints: (file, source line). Remove an entry when the print is cleaned up.
KNOWN = {
    ("src/shop/cart.py", 'print("cart updated")'),
    ("src/shop/cart.py", 'print("no such item")'),
    ("src/shop/cart.py", 'print("pricing line")'),
    ("src/shop/inventory.py", 'print("out of stock")'),
    ("src/shop/orders.py", 'print("empty order")'),
    ("src/shop/orders.py", 'print("order placed")'),
    ("src/shop/orders.py", 'print("cart cleared")'),
    ("src/shop/orders.py", 'print("order cancelled")'),
    ("src/shop/pricing.py", 'print("negative quantity")'),
    ("src/shop/pricing.py", 'print("bad discount")'),
    ("src/shop/pricing.py", 'print("tax computed")'),
    ("src/shop/report.py", 'print("summary built")'),
    ("src/shop/report.py", 'print("count:", report["count"])'),
    ("src/shop/report.py", 'print("done")'),
}


def main():
    if tinylint.__version__ != PINNED_TINYLINT:
        print(f"tinylint {tinylint.__version__} vendored, expected {PINNED_TINYLINT}")
        return 2
    failed = False
    seen = set()
    for f in sorted((ROOT / "src").rglob("*.py")):
        rel = f.relative_to(ROOT).as_posix()
        for v in tinylint.check_file(f, RULES):
            key = (rel, v.text)
            if v.rule == "no-print":
                seen.add(key)
                if key in KNOWN:
                    continue
            print(f"{rel}:{v.line}: {v.rule}: {v.text}")
            failed = True
    for rel, text in sorted(KNOWN - seen):
        print(f"{rel}: {text} is recorded but gone; remove it from KNOWN")
        failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
