import csv


def load_requests(path):
    with open(path, newline="") as f:
        return [{"id": r["id"], "ts": int(r["ts"]), "session": r["session"], "status": int(r["status"])}
                for r in csv.DictReader(f)]


def load_map(path, key, value):
    with open(path, newline="") as f:
        return {r[key]: r[value] for r in csv.DictReader(f)}
