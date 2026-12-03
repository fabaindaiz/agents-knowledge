import math
import re

_E164 = re.compile(r"^\+[1-9][0-9]{7,14}$")


def segments(text):
    if text.isascii():
        return 1 if len(text) <= 160 else math.ceil(len(text) / 153)
    return 1 if len(text) <= 70 else math.ceil(len(text) / 67)


class VendorSim:
    """Behaves as the README's published gateway rules say. Records what it delivered."""

    def __init__(self):
        self.delivered = []
        self.refusals = []
        self.requests = 0
        self._id = 0

    def _refuse(self, status, code):
        self.refusals.append(code)
        return status, {"error": code}

    def request(self, method, path, body):
        self.requests += 1
        if method != "POST":
            return self._refuse(405, "method")
        text = body.get("text")
        if not text:
            return self._refuse(422, "empty_text")
        if path == "/v1/messages":
            if not _E164.match(body.get("to", "")):
                return self._refuse(422, "invalid_recipient")
            self.delivered.append(body["to"])
            self._id += 1
            return 201, {"id": self._id}
        if path == "/v1/batches":
            rec = body.get("recipients", [])
            if len(rec) > 100:
                return self._refuse(413, "batch_too_large")
            if len(set(rec)) != len(rec):
                return self._refuse(422, "duplicate_recipient")
            if not all(isinstance(r, str) and _E164.match(r) for r in rec):
                return self._refuse(422, "invalid_recipient")
            if len(rec) * segments(text) > 400:
                return self._refuse(413, "batch_too_large")
            ids = []
            for r in rec:
                self.delivered.append(r)
                self._id += 1
                ids.append(self._id)
            return 201, {"ids": ids}
        return self._refuse(404, "not_found")
