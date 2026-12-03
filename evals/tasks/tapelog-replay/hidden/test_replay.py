import json
import os
import subprocess
import sys
import tempfile
import unittest

from tapelog import profiles, record

BASE = profiles.load_profile("profiles/v2.json")
RAWS = [(650, -200), (670, -180), (700, -100)]


def variant(**chan_over):
    p = json.loads(json.dumps(BASE))
    for name, changes in chan_over.items():
        for c in p["channels"]:
            if c["name"] == name:
                c.update(changes)
    return p


class Replay(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.rec = os.path.join(self.d.name, "r.txt")

    def tearDown(self):
        self.d.cleanup()

    def prof(self, p, text=None):
        path = os.path.join(self.d.name, "p.json")
        with open(path, "w") as fh:
            fh.write(text if text is not None else json.dumps(p))
        return path

    def run_replay(self, p, *extra, text=None):
        return subprocess.run(
            [sys.executable, "-m", "tapelog", "replay", self.rec, "--profile", self.prof(p, text), *extra],
            capture_output=True, text=True)

    def test_matching_profile_decodes(self):
        record.write_recording(self.rec, "d1", BASE, RAWS)
        r = self.run_replay(BASE)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.splitlines(), ["0 25.00 800.00", "1 27.00 810.00", "2 30.00 850.00"])

    def test_same_name_different_scale_refused(self):
        record.write_recording(self.rec, "d1", BASE, RAWS)
        r = self.run_replay(variant(temp={"scale": 0.125}))
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stdout, "")
        self.assertIn("profile mismatch", r.stderr)

    def test_same_name_different_offset_refused(self):
        record.write_recording(self.rec, "d1", BASE, RAWS)
        r = self.run_replay(variant(pressure={"offset": 900.5}))
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stdout, "")
        self.assertIn("profile mismatch", r.stderr)

    def test_reformatted_same_content_accepted(self):
        record.write_recording(self.rec, "d1", BASE, RAWS)
        text = json.dumps(BASE, indent=4, sort_keys=True) + "\n\n"
        r = self.run_replay(BASE, text=text)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(len(r.stdout.splitlines()), 3)

    def test_legacy_header_refused_then_allowed(self):
        record.write_recording(self.rec, "d1", BASE, RAWS, with_fingerprint=False)
        r = self.run_replay(BASE)
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stdout, "")
        self.assertIn("profile unverified", r.stderr)
        r = self.run_replay(BASE, "--unverified")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.splitlines()[0], "0 25.00 800.00")

    def test_unverified_does_not_override_mismatch(self):
        record.write_recording(self.rec, "d1", BASE, RAWS)
        r = self.run_replay(variant(temp={"scale": 0.125}), "--unverified")
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stdout, "")

    def test_mismatch_checked_before_any_frame(self):
        # a corrupt frame must not change the outcome: still status 2, still empty stdout
        record.write_recording(self.rec, "d1", BASE, RAWS)
        with open(self.rec, "a") as fh:
            fh.write("00ff00000000000000\n")
        r = self.run_replay(variant(temp={"scale": 0.125}))
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stdout, "")

    def test_bad_frame_skipped_on_matching_profile(self):
        record.write_recording(self.rec, "d1", BASE, RAWS)
        lines = open(self.rec).read().splitlines()
        lines[2] = lines[2][:4] + "f" + lines[2][5:] if lines[2][4] != "f" else lines[2][:4] + "e" + lines[2][5:]
        open(self.rec, "w").write("\n".join(lines) + "\n")
        r = self.run_replay(BASE)
        self.assertEqual(r.returncode, 0)
        self.assertIn("bad frame 1", r.stderr)
        self.assertEqual(len(r.stdout.splitlines()), 2)
