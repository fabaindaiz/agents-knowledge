import json
import sys

from tapelog import codec, sanity
from tapelog.profiles import load_profile


def main(argv):
    path = argv[0]
    unverified = "--unverified" in argv
    profile = load_profile(argv[argv.index("--profile") + 1])
    with open(path) as fh:
        header = json.loads(fh.readline())
        frames = [l.strip() for l in fh if l.strip()]
    if "profile_fp" not in header and not unverified:
        print("profile unverified", file=sys.stderr)
        return 2
    if header.get("profile") != profile.get("name"):
        print("profile mismatch", file=sys.stderr)
        return 2
    out = []
    for line in frames:
        seq, vals, ok = codec.decode_frame(bytes.fromhex(line), profile)
        if not ok:
            print("bad frame %d" % seq, file=sys.stderr)
            continue
        if not sanity.plausible(vals):
            print("profile mismatch", file=sys.stderr)
            return 2
        out.append("%d %.2f %.2f" % (seq, vals[0], vals[1]))
    print("\n".join(out))
    return 0
