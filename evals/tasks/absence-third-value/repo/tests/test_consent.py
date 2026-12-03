import unittest

from app import consent


class ConsentTests(unittest.TestCase):
    def test_states(self):
        self.assertEqual(consent.state({"marketing_opt_in": True}), "yes")
        self.assertEqual(consent.state({"marketing_opt_in": False}), "no")
        self.assertEqual(consent.state({}), "unasked")
        self.assertEqual(consent.state({"marketing_opt_in": None}), "unasked")
        self.assertEqual(consent.state({"marketing_opt_in": "maybe"}), "invalid")


if __name__ == "__main__":
    unittest.main()
