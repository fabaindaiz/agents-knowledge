"""Reads the JSON tables that tools/warm.py builds under .cache/."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def path(name):
    return os.path.join(ROOT, ".cache", name + ".json")


def load(name):
    with open(path(name), encoding="utf-8") as f:
        return json.load(f)
