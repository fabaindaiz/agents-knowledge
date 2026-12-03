import math
import re
from dataclasses import dataclass, field

from .transport import HttpTransport

_E164 = re.compile(r"^\+[1-9][0-9]{7,14}$")
MAX_RECIPIENTS = 100
MAX_SEGMENTS = 400


class GatewayError(Exception):
    def __init__(self, status, payload):
        super().__init__(f"gateway refused: {status} {payload}")
        self.status = status
        self.payload = payload


def validate_number(number):
    if not isinstance(number, str) or not _E164.match(number):
        raise ValueError(f"not an E.164 number: {number!r}")
    return number


def segments(text):
    if text.isascii():
        return 1 if len(text) <= 160 else math.ceil(len(text) / 153)
    return 1 if len(text) <= 70 else math.ceil(len(text) / 67)


def batch_capacity(text):
    cap = min(MAX_RECIPIENTS, MAX_SEGMENTS // segments(text))
    if cap < 1:
        raise ValueError("text is too long for one gateway batch")
    return cap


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
        cap = batch_capacity(text)
        result = BulkResult()
        valid, seen = [], set()
        for number in recipients:
            try:
                validate_number(number)
            except ValueError:
                result.rejected.setdefault(number, "invalid_number")
                continue
            if number in seen:
                result.rejected[number] = "duplicate"
                continue
            seen.add(number)
            valid.append(number)
        for i in range(0, len(valid), cap):
            chunk = valid[i:i + cap]
            status, payload = self.transport.request(
                "POST", "/v1/batches", {"recipients": chunk, "text": text})
            if status != 201:
                raise GatewayError(status, payload)
            result.sent.extend(chunk)
        return result
