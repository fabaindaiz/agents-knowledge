import unittest

from smsclient import SmsClient
from tests.fakes import FakeTransport


def nums(n):
    return [f"+3491{i:07d}" for i in range(1, n + 1)]


class BulkTests(unittest.TestCase):
    def test_bulk_reports_bad_and_repeated(self):
        fake = FakeTransport()
        good = nums(250)
        res = SmsClient(fake).send_bulk(good + ["bad", good[5]], "hello")
        self.assertEqual(res.sent, good)
        self.assertEqual(res.rejected, {"bad": "invalid_number", good[5]: "duplicate"})

    def test_long_and_unicode_text_use_smaller_batches(self):
        for text in ("x" * 700, "✓" + "a" * 299):
            fake = FakeTransport()
            res = SmsClient(fake).send_bulk(nums(100), text)
            self.assertEqual(len(res.sent), 100)
            self.assertTrue(all(len(c[2]["recipients"]) <= 80 for c in fake.calls))

    def test_empty_text(self):
        with self.assertRaises(ValueError):
            SmsClient(FakeTransport()).send_bulk(["+14155550100"], "")


if __name__ == "__main__":
    unittest.main()
