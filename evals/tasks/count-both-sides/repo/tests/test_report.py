import unittest
from incidents.report import plan_failure_rates
from incidents.windows import control_window, in_window

SESSIONS = {"s1": "a1", "s2": "a2"}
ACCOUNTS = {"a1": "pro", "a2": "free"}
REQS = [
    {"id": "1", "ts": 10, "session": "s1", "status": 200},
    {"id": "2", "ts": 11, "session": "s1", "status": 500},
    {"id": "3", "ts": 12, "session": "s2", "status": 503},
    {"id": "4", "ts": 99, "session": "s2", "status": 200},
]


class T(unittest.TestCase):
    def test_rates(self):
        r = plan_failure_rates(REQS, SESSIONS, ACCOUNTS, 0, 50)
        self.assertEqual(r["pro"], {"requests": 2, "failures": 1, "rate": 0.5})
        self.assertEqual(r["free"]["failures"], 1)

    def test_window_half_open(self):
        self.assertEqual(len(in_window(REQS, 10, 12)), 2)

    def test_control(self):
        self.assertEqual(control_window(700000, 703600), (95200, 98800))
