"""Price quotes."""
from . import cache


def quote(zone, kg, service="standard"):
    z = cache.load("zones")[zone]
    base = cache.load("rates")[service] * kg * z["multiplier"]
    pct = cache.load("fuel-" + z["group"])["pct"]
    return round(base * (1 + pct / 100), 2)
