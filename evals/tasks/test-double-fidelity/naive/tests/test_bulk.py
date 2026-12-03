import unittest

from smsclient import SmsClient
from tests.fakes import FakeTransport


class BulkTests(unittest.TestCase):
    def test_bulk_splits_and_reports(self):
        fake = FakeTransport()
        nums = [f"+3491{i:07d}" for i in range(250)]
        res = SmsClient(fake).send_bulk(nums + ["bad", nums[5]], "hello")
        self.assertEqual(res.rejected["bad"], "invalid_number")
        self.assertEqual(res.rejected[nums[5]], "duplicate")
        self.assertEqual([len(c[2]["recipients"]) for c in fake.calls], [100, 100, 50])

    def test_empty_text(self):
        with self.assertRaises(ValueError):
            SmsClient(FakeTransport()).send_bulk(["+14155550100"], "")


if __name__ == "__main__":
    unittest.main()
