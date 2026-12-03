import unittest
from incidents.report import incident_summary, plan_failure_rates
from incidents.windows import WEEK

SESSIONS = {"p1": "a1", "f1": "a2"}
ACCOUNTS = {"a1": "pro", "a2": "free"}
START, END = 5 * WEEK, 5 * WEEK + 3600


def req(i, ts, session, failed):
    return {"id": str(i), "ts": ts, "session": session, "status": 500 if failed else 200}


def build():
    rs, n = [], 0

    def add(ts0, session, count, fails):
        nonlocal n
        for k in range(count):
            n += 1
            rs.append(req(n, ts0 + k, session, k < fails))

    # incident window: 40 attributed pro (4 fail), 60 with a session the table lacks (50 fail)
    add(START, "p1", 40, 4)
    add(START + 100, "ghost", 60, 50)
    # control window: 50 pro (5 fail), 50 free (15 fail), 4 unresolved (0 fail)
    add(START - WEEK, "p1", 50, 5)
    add(START - WEEK + 100, "f1", 50, 15)
    add(START - WEEK + 200, "ghost", 4, 0)
    # incident free traffic: 50 requests, 15 fail (same as control)
    add(START + 200, "f1", 50, 15)
    # outside both windows
    add(START + 9000, "ghost", 30, 30)
    return rs


class T(unittest.TestCase):
    def setUp(self):
        self.rs = build()
        self.s = incident_summary(self.rs, SESSIONS, ACCOUNTS, START, END)

    def test_window_totals_match_the_log(self):
        raw = [r for r in self.rs if START <= r["ts"] < END]
        self.assertEqual(self.s["window"]["requests"], len(raw))
        self.assertEqual(self.s["window"]["failures"], sum(r["status"] >= 500 for r in raw))

    def test_control_totals_match_the_log(self):
        raw = [r for r in self.rs if START - WEEK <= r["ts"] < END - WEEK]
        self.assertEqual(self.s["control"]["requests"], len(raw))

    def test_unresolved_counted_as_unknown(self):
        u = self.s["plans"]["unknown"]
        self.assertAlmostEqual(u["incident_rate"], 50 / 60)
        self.assertAlmostEqual(u["control_rate"], 0.0)
        self.assertTrue(u["elevated"])

    def test_plan_failure_rates_keeps_unknown(self):
        r = plan_failure_rates(self.rs, SESSIONS, ACCOUNTS, START, END)
        self.assertEqual(r["unknown"]["requests"], 60)
        self.assertEqual(r["unknown"]["failures"], 50)

    def test_steady_plan_not_elevated(self):
        f = self.s["plans"]["free"]
        self.assertAlmostEqual(f["incident_rate"], 0.3)
        self.assertAlmostEqual(f["delta"], 0.0)
        self.assertFalse(f["elevated"])
        self.assertFalse(self.s["plans"]["pro"]["elevated"])
