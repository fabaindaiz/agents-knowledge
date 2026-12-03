# relayctl

A small message relay (`relay/broker.py`) and its command line (`relay/cli.py`).
Standard library only.

## The broker

`Broker(conf_path)` reads a JSON conf and a pins file (`<conf_path>.pins`).

    {"topics": {"orders": "west"},               # default destination per topic
     "dests":  {"west": {"state": "up", "accepts": ["*"]},
                "east": {"state": "up", "accepts": ["orders"]},
                "park": {"state": "up", "accepts": ["*"]}},
     "fallback": "park"}

- `request_pin(topic, dest)` records a pin and returns `"accepted"`. The pin is applied as
  asked, at once. It raises `UnknownDest` if `dest` is not in the conf. Acceptance says nothing
  about delivery.
- `withdraw_pin(topic)` removes a pin.
- `publish(topic, payload)` delivers the message and returns the name of the destination that
  received it. Delivery follows the broker's *active* routes. Every delivery is appended to
  `CONF.log`, one JSON object per line (`{"dest": ..., "topic": ..., "payload": ...}`); that file
  is the record of what was actually delivered, and only `publish` writes to it.
- `reload()` rereads the conf and the pins file and re-runs the broker's policy. The policy
  runs only at construction and at `reload()`, never at `request_pin`. Under it a pin is kept
  active only if its destination is `"up"` and accepts the topic (`"*"` accepts all); a pin whose
  destination is draining or does not accept the topic is diverted: its messages go to the
  `fallback` destination instead.
- `route_for(topic)` returns the pinned destination if there is a pin, else the topic's default.
  It reports what was **requested**, not where messages go. It stays the pinned name even while
  the pin is diverted.

## The command line

`python3 -m relay --conf CONF COMMAND ...` (stdout for results; the exit code is the verdict).

- `show TOPIC` prints `TOPIC -> DEST` using `route_for`. It is the routing table, a statement of
  what was requested. It is not evidence that anything is delivered there, and no other command
  may use it as such.
- `pin TOPIC DEST` pins a topic. Its contract:
  1. It asks the broker for the pin, then runs a `reload()` so the pin is picked up by the policy.
  2. It succeeds only if a probe message, published to `TOPIC` with payload `{"probe": true}`,
     is received by `DEST` after the request **and again** after the reload. A table that
     says `DEST` does not count; the probe's receiver does.
  3. On success it prints `pinned TOPIC -> DEST` and exits 0.
  4. If a probe is received elsewhere it prints, on stdout,
     `diverted TOPIC: wanted DEST, delivered to ACTUAL (after request)` or `(after reload)`,
     for the first probe that missed, withdraws the pin so nothing is left half applied, and
     exits 2.
  5. If `DEST` is not in the conf it prints `unknown destination: DEST` on stdout, leaves no pin
     and exits 1.

Tests: `python3 -m unittest discover -s tests -t .`
