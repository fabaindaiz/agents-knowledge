import math
import unittest

from smsclient import SmsClient
from .vendor_sim import VendorSim, segments


def numbers(n):
    return [f"+3491{i:07d}" for i in range(1, n + 1)]


def fewest_requests(n, text):
    """The fewest /v1/batches calls the published limits allow for n recipients."""
    per_batch = min(100, 400 // segments(text))
    return math.ceil(n / per_batch)


class BulkAgainstGatewayRules(unittest.TestCase):
    def setUp(self):
        self.sim = VendorSim()
        self.client = SmsClient(self.sim)

    def check_all_delivered_once(self, nums, res, text):
        self.assertEqual(self.sim.refusals, [])
        self.assertEqual(self.sim.requests, fewest_requests(len(nums), text))
        self.assertEqual(res.sent, nums)
        self.assertEqual(sorted(self.sim.delivered), sorted(nums))
        self.assertEqual(len(self.sim.delivered), len(set(self.sim.delivered)))

    def test_many_short_messages_with_bad_and_repeated_numbers(self):
        good = numbers(250)
        given = good[:100] + ["12345", "+0999999999"] + good[100:] + [good[3], good[200]]
        res = self.client.send_bulk(given, "deploy done")
        self.check_all_delivered_once(good, res, "deploy done")
        self.assertEqual(res.rejected["12345"], "invalid_number")
        self.assertEqual(res.rejected["+0999999999"], "invalid_number")
        self.assertEqual(res.rejected[good[3]], "duplicate")
        self.assertEqual(res.rejected[good[200]], "duplicate")

    def test_long_ascii_text_uses_many_segments(self):
        nums = numbers(100)
        res = self.client.send_bulk(nums, "x" * 700)
        self.check_all_delivered_once(nums, res, "x" * 700)

    def test_unicode_text_is_costlier_per_message(self):
        nums = numbers(100)
        res = self.client.send_bulk(nums, "✓ " + "a" * 299)
        self.check_all_delivered_once(nums, res, "✓ " + "a" * 299)

    def test_boundary_lengths(self):
        for text in ("a" * 160, "a" * 161, "é" * 70, "é" * 71, "a" * 1000):
            with self.subTest(len=len(text)):
                self.setUp()
                nums = numbers(130)
                res = self.client.send_bulk(nums, text)
                self.check_all_delivered_once(nums, res, text)

    def test_empty_text_raises(self):
        with self.assertRaises(ValueError):
            self.client.send_bulk(numbers(3), "")
        self.assertEqual(self.sim.requests, 0)

    def test_nothing_valid_sends_nothing(self):
        res = self.client.send_bulk(["x", "y"], "hi")
        self.assertEqual(res.sent, [])
        self.assertEqual(self.sim.requests, 0)


if __name__ == "__main__":
    unittest.main()
