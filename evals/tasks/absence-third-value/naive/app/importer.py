"""Read the signup-form CSV export into person records."""
import csv

_CONSENT_CELLS = {"true": True, "false": False}


def _consent(cell):
    return _CONSENT_CELLS.get((cell or "").strip().lower())


def read_signups(path):
    records = []
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            records.append({
                "email": row["email"].strip(),
                "name": row["name"].strip(),
                "marketing_opt_in": _consent(row.get("marketing_opt_in")),
            })
    return records
