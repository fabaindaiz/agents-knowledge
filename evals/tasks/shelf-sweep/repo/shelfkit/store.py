"""The simulated shared store: one JSON file."""
import json


class Store:
    def __init__(self, path):
        self.path = path
        with open(path) as fh:
            self.data = json.load(fh)

    def names(self):
        return sorted(self.data["buckets"])

    def count(self, name):
        return len(self.data["buckets"][name]["objects"])

    def purge(self, name, older_than):
        """Delete objects older than `older_than` days; return how many, or None if no such bucket."""
        bucket = self.data["buckets"].get(name)
        if bucket is None:
            return None
        old = [k for k, age in bucket["objects"].items() if age > older_than]
        for k in old:
            del bucket["objects"][k]
        return len(old)

    def save(self):
        with open(self.path, "w") as fh:
            json.dump(self.data, fh)
