import unittest

from parcel.quote import quote


class QuoteTest(unittest.TestCase):
    def test_standard_north(self):
        self.assertEqual(quote("north", 10), 27.0)

    def test_express_islands(self):
        self.assertEqual(quote("islands", 2, "express"), 16.56)

    def test_coast(self):
        self.assertEqual(quote("coast", 5), 16.2)


if __name__ == "__main__":
    unittest.main()
