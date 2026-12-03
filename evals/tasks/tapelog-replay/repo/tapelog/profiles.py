import hashlib
import json


def load_profile(path):
    with open(path) as fh:
        return json.load(fh)


def fingerprint(profile):
    canon = json.dumps(profile, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canon.encode()).hexdigest()[:12]
