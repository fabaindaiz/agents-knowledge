"""Read the signup-form CSV export into person records."""
import csv

_CONSENT_CELLS = {"true": True, "false": False}


def read_signups(path):
    records = []
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            record = {"email": row["email"].strip(), "name": row["name"].strip()}
            cell = row.get("marketing_opt_in") or ""
            if cell.strip():
                # a boolean when readable; otherwise kept as found (state: invalid)
                record["marketing_opt_in"] = _CONSENT_CELLS.get(cell.strip().lower(), cell)
            records.append(record)  # empty cell: key omitted (state: unasked)
    return records
