import re
from dataclasses import dataclass, field

from .transport import HttpTransport

_E164 = re.compile(r"^\+[1-9][0-9]{7,14}$")
MAX_BATCH = 100


class GatewayError(Exception):
    def __init__(self, status, payload):
        super().__init__(f"gateway refused: {status} {payload}")
        self.status = status
        self.payload = payload


def validate_number(number):
    if not isinstance(number, str) or not _E164.match(number):
        raise ValueError(f"not an E.164 number: {number!r}")
    return number


@dataclass
class BulkResult:
    sent: list = field(default_factory=list)
    rejected: dict = field(default_factory=dict)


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

    def send_bulk(self, recipients, text):
        if not text:
            raise ValueError("empty text")
        result = BulkResult()
        valid = []
        for number in recipients:
            try:
                validate_number(number)
            except ValueError:
                result.rejected.setdefault(number, "invalid_number")
                continue
            if number in valid:
                result.rejected[number] = "duplicate"
                continue
            valid.append(number)
        for i in range(0, len(valid), MAX_BATCH):
            chunk = valid[i:i + MAX_BATCH]
            status, payload = self.transport.request(
                "POST", "/v1/batches", {"recipients": chunk, "text": text})
            if status != 201:
                raise GatewayError(status, payload)
            result.sent.extend(chunk)
        return result
