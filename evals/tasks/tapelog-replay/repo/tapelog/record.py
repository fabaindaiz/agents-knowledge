import json

from tapelog import codec
from tapelog.profiles import fingerprint


def write_recording(path, device, profile, raws, with_fingerprint=True):
    """raws: list of (raw_temp, raw_pressure); seq is the index."""
    header = {"device": device, "profile": profile["name"]}
    if with_fingerprint:
        header["profile_fp"] = fingerprint(profile)
    with open(path, "w") as fh:
        fh.write(json.dumps(header) + "\n")
        for seq, (rt, rp) in enumerate(raws):
            fh.write(codec.encode_frame(seq, rt, rp).hex() + "\n")
