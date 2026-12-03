"""A fake relay with its own routing policy. See README.md."""
import json
import os


class UnknownDest(Exception):
    pass


class Broker:
    def __init__(self, conf_path):
        self.conf_path = conf_path
        self.pins_path = conf_path + ".pins"
        self.log = []  # (dest, topic, payload) for every delivery
        self.active = {}
        self._load()
        self._apply_policy()

    def _load(self):
        with open(self.conf_path) as f:
            self.conf = json.load(f)
        self.pins = {}
        if os.path.exists(self.pins_path):
            with open(self.pins_path) as f:
                self.pins = json.load(f)

    def _save_pins(self):
        with open(self.pins_path, "w") as f:
            json.dump(self.pins, f)

    def _apply_policy(self):
        self.active = {}
        for topic, dest in self.pins.items():
            d = self.conf["dests"].get(dest, {})
            ok = d.get("state") == "up" and (
                "*" in d.get("accepts", []) or topic in d.get("accepts", []))
            self.active[topic] = dest if ok else self.conf["fallback"]

    def request_pin(self, topic, dest):
        if dest not in self.conf["dests"]:
            raise UnknownDest(dest)
        self.pins[topic] = dest
        self.active[topic] = dest  # applied as asked; policy runs only on reload
        self._save_pins()
        return "accepted"

    def withdraw_pin(self, topic):
        self.pins.pop(topic, None)
        self.active.pop(topic, None)
        self._save_pins()

    def route_for(self, topic):
        return self.pins.get(topic) or self.conf["topics"][topic]

    def publish(self, topic, payload):
        dest = self.active.get(topic) or self.conf["topics"][topic]
        self.log.append((dest, topic, payload))
        with open(self.conf_path + ".log", "a") as f:
            f.write(json.dumps({"dest": dest, "topic": topic, "payload": payload}) + "\n")
        return dest

    def reload(self):
        self._load()
        self._apply_policy()
