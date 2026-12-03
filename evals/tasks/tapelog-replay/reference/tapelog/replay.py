import sys

from tapelog import codec
from tapelog.profiles import fingerprint, load_profile


def main(argv):
    path = argv[0]
    unverified = "--unverified" in argv
    profile = load_profile(argv[argv.index("--profile") + 1])
    import json
    with open(path) as fh:
        header = json.loads(fh.readline())
        frames = [l.strip() for l in fh if l.strip()]
    fp = header.get("profile_fp")
    if fp is None:
        if not unverified:
            print("profile unverified", file=sys.stderr)
            return 2
    elif fp != fingerprint(profile):
        print("profile mismatch", file=sys.stderr)
        return 2
    out = []
    for line in frames:
        seq, vals, ok = codec.decode_frame(bytes.fromhex(line), profile)
        if not ok:
            print("bad frame %d" % seq, file=sys.stderr)
            continue
        out.append("%d %.2f %.2f" % (seq, vals[0], vals[1]))
    print("\n".join(out))
    return 0
