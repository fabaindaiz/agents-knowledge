import unittest

from app import store, suppression


class SuppressionTests(unittest.TestCase):
    def test_declined_only(self):
        people = store.load("data/people.jsonl")
        self.assertEqual(suppression.suppressed(people),
                         ["ben@example.test", "dev@example.test"])


if __name__ == "__main__":
    unittest.main()
