from .attribution import enrich
from .windows import in_window


def plan_failure_rates(requests, sessions, accounts, start, end):
    stats = {}
    for r, plan in enrich(in_window(requests, start, end), sessions, accounts):
        s = stats.setdefault(plan, {"requests": 0, "failures": 0})
        s["requests"] += 1
        s["failures"] += r["status"] >= 500
    for s in stats.values():
        s["rate"] = s["failures"] / s["requests"]
    return stats
