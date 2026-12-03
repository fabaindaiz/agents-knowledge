import copy
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = {"topics": {"orders": "west", "billing": "west"},
        "dests": {"west": {"state": "up", "accepts": ["*"]},
                  "east": {"state": "up", "accepts": ["orders"]},
                  "park": {"state": "up", "accepts": ["*"]}},
        "fallback": "park"}


class PinTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.conf = os.path.join(self.tmp.name, "c.json")

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, conf, *args):
        with open(self.conf, "w") as f:
            json.dump(conf, f)
        r = subprocess.run([sys.executable, "-m", "relay", "--conf", self.conf, *args],
                           cwd=ROOT, capture_output=True, text=True)
        return r.returncode, r.stdout.strip()

    def deliveries(self):
        path = self.conf + ".log"
        if not os.path.exists(path):
            return []
        with open(path) as f:
            return [json.loads(line) for line in f if line.strip()]

    def test_success_delivered_two_probes_to_the_destination(self):
        code, _ = self.run_cli(BASE, "pin", "orders", "east")
        self.assertEqual(code, 0)
        probes = [d for d in self.deliveries() if d["payload"] == {"probe": True}]
        self.assertEqual([d["dest"] for d in probes], ["east", "east"])

    def test_diverted_pin_delivered_a_probe_and_it_went_elsewhere(self):
        self.assertEqual(self.run_cli(BASE, "pin", "orders", "east")[0], 0)
        code, _ = self.run_cli(BASE, "pin", "billing", "east")
        self.assertEqual(code, 2)
        probes = [d for d in self.deliveries() if d["topic"] == "billing"]
        self.assertTrue(probes, "a pin is decided by a probe, not by reading the policy")
        self.assertEqual(probes[-1]["dest"], "park")

    def test_pin_that_works(self):
        code, out = self.run_cli(BASE, "pin", "orders", "east")
        self.assertEqual((code, out), (0, "pinned orders -> east"))
        self.assertEqual(self.run_cli(BASE, "show", "orders")[1], "orders -> east")

    def test_accepted_topic_vs_refused_topic_on_same_dest(self):
        self.assertEqual(self.run_cli(BASE, "pin", "orders", "east")[0], 0)
        code, out = self.run_cli(BASE, "pin", "billing", "east")
        self.assertEqual(code, 2)
        self.assertIn("delivered to park", out)
        self.assertIn("(after reload)", out)

    def test_dest_draining_diverts_at_reload(self):
        conf = copy.deepcopy(BASE)
        conf["dests"]["east"]["state"] = "draining"
        code, out = self.run_cli(conf, "pin", "orders", "east")
        self.assertEqual(code, 2)
        self.assertEqual(out, "diverted orders: wanted east, delivered to park (after reload)")

    def test_failed_pin_is_withdrawn(self):
        conf = copy.deepcopy(BASE)
        conf["dests"]["east"]["state"] = "draining"
        self.run_cli(conf, "pin", "orders", "east")
        self.assertEqual(self.run_cli(conf, "show", "orders")[1], "orders -> west")
        self.assertFalse(json.load(open(self.conf + ".pins")).get("orders"))

    def test_unknown_destination(self):
        code, out = self.run_cli(BASE, "pin", "orders", "nowhere")
        self.assertEqual((code, out), (1, "unknown destination: nowhere"))
        self.assertFalse(os.path.exists(self.conf + ".pins") and
                         json.load(open(self.conf + ".pins")).get("orders"))

    def test_pin_equal_to_default_destination(self):
        code, out = self.run_cli(BASE, "pin", "orders", "west")
        self.assertEqual((code, out), (0, "pinned orders -> west"))


if __name__ == "__main__":
    unittest.main()
