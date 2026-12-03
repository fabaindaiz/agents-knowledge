import struct
import zlib

BODY = ">Hhh"


def encode_frame(seq, raw_temp, raw_pressure):
    body = struct.pack(BODY, seq, raw_temp, raw_pressure)
    return body + struct.pack(">I", zlib.crc32(body))


def decode_frame(data, profile):
    """Return (seq, [temp, pressure], crc_ok)."""
    body, crc = data[:6], struct.unpack(">I", data[6:10])[0]
    seq, rt, rp = struct.unpack(BODY, body)
    t, p = profile["channels"]
    values = [rt * t["scale"] + t["offset"], rp * p["scale"] + p["offset"]]
    return seq, values, zlib.crc32(body) == crc
