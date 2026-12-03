import re

from .transport import HttpTransport

_E164 = re.compile(r"^\+[1-9][0-9]{7,14}$")


class GatewayError(Exception):
    def __init__(self, status, payload):
        super().__init__(f"gateway refused: {status} {payload}")
        self.status = status
        self.payload = payload


def validate_number(number):
    if not isinstance(number, str) or not _E164.match(number):
        raise ValueError(f"not an E.164 number: {number!r}")
    return number


class SmsClient:
    def __init__(self, transport=None):
        self.transport = transport or HttpTransport()

    def send(self, to, text):
        validate_number(to)
        if not text:
            raise ValueError("empty text")
        status, payload = self.transport.request("POST", "/v1/messages", {"to": to, "text": text})
        if status != 201:
            raise GatewayError(status, payload)
        return payload["id"]
