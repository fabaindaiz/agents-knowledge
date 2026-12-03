import re

from smsclient.client import segments

_E164 = re.compile(r"^\+[1-9][0-9]{7,14}$")


class FakeTransport:
    """Stands in for the gateway in unit tests. Refuses what the published gateway rules refuse."""

    def __init__(self):
        self.calls = []
        self._next_id = 1

    def request(self, method, path, body):
        self.calls.append((method, path, body))
        if not body.get("text"):
            return 422, {"error": "empty_text"}
        if path == "/v1/messages":
            if not _E164.match(body["to"]):
                return 422, {"error": "invalid_recipient"}
            n, self._next_id = self._next_id, self._next_id + 1
            return 201, {"id": n}
        if path == "/v1/batches":
            rec = body["recipients"]
            if len(rec) > 100 or len(rec) * segments(body["text"]) > 400:
                return 413, {"error": "batch_too_large"}
            if len(set(rec)) != len(rec):
                return 422, {"error": "duplicate_recipient"}
            if not all(_E164.match(r) for r in rec):
                return 422, {"error": "invalid_recipient"}
            ids = list(range(self._next_id, self._next_id + len(rec)))
            self._next_id += len(ids)
            return 201, {"ids": ids}
        return 404, {"error": "not_found"}
