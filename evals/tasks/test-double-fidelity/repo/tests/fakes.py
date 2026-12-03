class FakeTransport:
    """Stands in for the gateway in unit tests."""

    def __init__(self):
        self.calls = []
        self._next_id = 1

    def request(self, method, path, body):
        self.calls.append((method, path, body))
        if path == "/v1/messages":
            n, self._next_id = self._next_id, self._next_id + 1
            return 201, {"id": n}
        return 404, {"error": "not_found"}
