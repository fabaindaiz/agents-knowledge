# smsclient

Small client our alerting service uses to text on-call staff through the Quill gateway.

## How we work

- Tests never talk to the network. Unit tests use `tests/fakes.py` (`FakeTransport`) instead of the
  gateway; only `HttpTransport` touches the network and nothing under `tests/` may use it.
- The client validates what it can before calling the gateway, so a bad input is our error, not a
  paid round trip.
- Run the suite with `python3 -m unittest discover -s tests -t .`.

## The gateway's published rules (Quill)

All calls are JSON. Any non-2xx answer is a refusal and the client raises `GatewayError`.

- Numbers are E.164: `+`, then 8 to 15 digits, the first not 0.
- `POST /v1/messages` with `{"to": number, "text": text}` sends one message: `201 {"id": n}`.
- `POST /v1/batches` with `{"recipients": [numbers], "text": text}` sends one text to many numbers:
  `201 {"ids": [n, ...]}`, one id per recipient, in order.
- A batch is refused (`422` or `413` with `{"error": code}`) when it has more than 100 recipients,
  names the same number twice, has an invalid number, or has empty text. It is also refused when its
  billable segments exceed 400, where segments = recipients x segments per message.
- Segments per message: text of only ASCII characters is 1 segment up to 160 characters, and 153
  characters per segment beyond that. Any other character makes the message UCS-2: 1 segment up to
  70 characters, and 67 characters per segment beyond that.

## What the client does

- `SmsClient.send(to, text)` sends one message and returns its id.
- `SmsClient.send_bulk(recipients, text)` (wanted next) sends one text to a list of numbers and
  returns a `BulkResult` with `sent` (numbers delivered to, in the order given) and `rejected`
  (a dict of number to reason). Numbers that are invalid (`"invalid_number"`) or repeated
  (`"duplicate"`, the first occurrence is kept) are reported in `rejected`, not raised, and the rest
  still go out. Every valid distinct number gets the text exactly once, however many are given.
  `send_bulk` sends through `/v1/batches`, splitting into as few gateway requests as the
  published limits allow. Empty text raises `ValueError`.
