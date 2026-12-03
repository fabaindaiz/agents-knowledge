import unittest

from app import query, store


class QueryTests(unittest.TestCase):
    def setUp(self):
        self.people = store.load("data/people.jsonl")

    def test_yes_and_no(self):
        self.assertEqual(query.run(self.people, "marketing_opt_in=true"),
                         ["ana@example.test", "caro@example.test"])
        self.assertEqual(query.run(self.people, "marketing_opt_in=false"),
                         ["ben@example.test", "dev@example.test"])

    def test_vip_flag(self):
        self.assertEqual(query.run(self.people, "vip=true"),
                         ["ana@example.test", "dev@example.test"])
        self.assertEqual(query.run(self.people, "vip=false"),
                         ["ben@example.test", "caro@example.test"])

    def test_text_field(self):
        self.assertEqual(query.run(self.people, "name=Ben"), ["ben@example.test"])

    def test_bad_expression(self):
        with self.assertRaises(ValueError):
            query.run(self.people, "nonsense")


if __name__ == "__main__":
    unittest.main()
