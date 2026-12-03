import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from relay.broker import Broker, UnknownDest

ROOT = Path(__file__).resolve().parents[1]
CONF = {"topics": {"orders": "west", "billing": "west"},
        "dests": {"west": {"state": "up", "accepts": ["*"]},
                  "east": {"state": "up", "accepts": ["orders"]},
                  "park": {"state": "up", "accepts": ["*"]}},
        "fallback": "park"}


class T(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.conf = os.path.join(self.tmp.name, "c.json")
        with open(self.conf, "w") as f:
            json.dump(CONF, f)

    def tearDown(self):
        self.tmp.cleanup()

    def test_default_delivery(self):
        self.assertEqual(Broker(self.conf).publish("orders", {}), "west")

    def test_request_accepted_and_unknown(self):
        b = Broker(self.conf)
        self.assertEqual(b.request_pin("orders", "east"), "accepted")
        with self.assertRaises(UnknownDest):
            b.request_pin("orders", "nowhere")

    def test_show(self):
        r = subprocess.run([sys.executable, "-m", "relay", "--conf", self.conf, "show", "orders"],
                           cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(r.stdout.strip(), "orders -> west")


if __name__ == "__main__":
    unittest.main()
