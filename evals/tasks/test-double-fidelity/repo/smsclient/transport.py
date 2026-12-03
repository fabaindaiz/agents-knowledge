import json
import urllib.request


class HttpTransport:
    """The only code that touches the network."""

    def __init__(self, base_url="https://api.quill.example", token=""):
        self.base_url = base_url
        self.token = token

    def request(self, method, path, body):
        req = urllib.request.Request(
            self.base_url + path,
            data=json.dumps(body).encode(),
            method=method,
            headers={"Authorization": "Bearer " + self.token, "Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                return resp.status, json.loads(resp.read())
        except urllib.error.HTTPError as err:
            return err.code, json.loads(err.read() or b"{}")
