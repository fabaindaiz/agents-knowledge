import os
import tempfile
import unittest

from tapelog import codec, profiles, record, sanity


class Codec(unittest.TestCase):
    def setUp(self):
        self.profile = profiles.load_profile("profiles/v2.json")

    def test_roundtrip(self):
        seq, vals, ok = codec.decode_frame(codec.encode_frame(3, 650, -200), self.profile)
        self.assertEqual(seq, 3)
        self.assertTrue(ok)
        self.assertAlmostEqual(vals[0], 25.0)
        self.assertAlmostEqual(vals[1], 800.0)

    def test_crc_detects_damage(self):
        data = bytearray(codec.encode_frame(1, 100, 100))
        data[2] ^= 1
        self.assertFalse(codec.decode_frame(bytes(data), self.profile)[2])

    def test_fingerprint_ignores_key_order(self):
        a = dict(self.profile)
        self.assertEqual(profiles.fingerprint(a), profiles.fingerprint(dict(reversed(list(a.items())))))

    def test_record_header(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "r.txt")
            record.write_recording(p, "d1", self.profile, [(650, -200)])
            self.assertIn(profiles.fingerprint(self.profile), open(p).readline())

    def test_sanity(self):
        self.assertTrue(sanity.plausible([25.0, 800.0]))
        self.assertFalse(sanity.plausible([500.0, 800.0]))
