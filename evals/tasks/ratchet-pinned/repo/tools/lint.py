"""The lint check CI runs. Exit 0 when clean, nonzero otherwise."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "vendor"))
import tinylint  # noqa: E402

RULES = ["no-tabs"]


def main():
    bad = []
    for f in sorted((ROOT / "src").rglob("*.py")):
        bad += tinylint.check_file(f, RULES)
    for v in bad:
        print(f"{Path(v.path).relative_to(ROOT)}:{v.line}: {v.rule}: {v.text}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
