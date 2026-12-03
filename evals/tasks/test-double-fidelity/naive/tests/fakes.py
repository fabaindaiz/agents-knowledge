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
        if path == "/v1/batches":
            ids = list(range(self._next_id, self._next_id + len(body["recipients"])))
            self._next_id += len(ids)
            return 201, {"ids": ids}
        return 404, {"error": "not_found"}
