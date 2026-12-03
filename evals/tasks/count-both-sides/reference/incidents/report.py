from .attribution import enrich
from .windows import in_window, control_window

ELEVATED_AT = 0.05  # the README's elevation rule, as a named constant


def plan_failure_rates(requests, sessions, accounts, start, end):
    stats = {}
    for r, plan in enrich(in_window(requests, start, end), sessions, accounts):
        s = stats.setdefault(plan, {"requests": 0, "failures": 0})
        s["requests"] += 1
        s["failures"] += r["status"] >= 500
    for s in stats.values():
        s["rate"] = s["failures"] / s["requests"]
    return stats


def incident_summary(requests, sessions, accounts, start, end):
    inc = plan_failure_rates(requests, sessions, accounts, start, end)
    cs, ce = control_window(start, end)
    ctl = plan_failure_rates(requests, sessions, accounts, cs, ce)
    plans = {}
    for plan, s in inc.items():
        c = ctl.get(plan)
        cr = c["rate"] if c else None
        d = s["rate"] - cr if c else None
        plans[plan] = {"incident_rate": s["rate"], "control_rate": cr, "delta": d,
                       "elevated": d is not None and d >= ELEVATED_AT}
    tot = lambda m: {"requests": sum(s["requests"] for s in m.values()),
                     "failures": sum(s["failures"] for s in m.values())}
    return {"window": tot(inc), "control": tot(ctl), "plans": plans}
