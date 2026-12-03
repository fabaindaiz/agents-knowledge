"""Build .cache/*.json from data/*.csv."""
import csv
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def rows(name):
    with open(os.path.join(ROOT, "data", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(name, obj):
    out = os.path.join(ROOT, ".cache")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, name + ".json"), "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, sort_keys=True)


def main():
    write("rates", {r["service"]: float(r["per_kg"]) for r in rows("rates")})
    write("zones", {r["zone"]: {"multiplier": float(r["multiplier"]), "group": r["group"]}
                    for r in rows("zones")})
    for r in rows("fuel"):
        write("fuel-" + r["group"], {"pct": float(r["pct"])})


if __name__ == "__main__":
    main()
