import unittest

from smsclient import SmsClient, validate_number
from tests.fakes import FakeTransport


class SendTests(unittest.TestCase):
    def test_send_returns_id_and_posts(self):
        fake = FakeTransport()
        client = SmsClient(fake)
        self.assertEqual(client.send("+34911222333", "hi"), 1)
        self.assertEqual(fake.calls, [("POST", "/v1/messages", {"to": "+34911222333", "text": "hi"})])

    def test_bad_number_never_reaches_gateway(self):
        fake = FakeTransport()
        with self.assertRaises(ValueError):
            SmsClient(fake).send("0911222333", "hi")
        self.assertEqual(fake.calls, [])

    def test_validate_number(self):
        self.assertEqual(validate_number("+14155550100"), "+14155550100")
        with self.assertRaises(ValueError):
            validate_number("+0123456789")


if __name__ == "__main__":
    unittest.main()
