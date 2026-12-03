"""Our workspace file: which buckets are ours."""
import json
import os


def declared_scope(path):
    """The `buckets` list of the workspace file; empty if the file or the list is missing."""
    if not os.path.exists(path):
        return []
    with open(path) as fh:
        return list(json.load(fh).get("buckets") or [])
