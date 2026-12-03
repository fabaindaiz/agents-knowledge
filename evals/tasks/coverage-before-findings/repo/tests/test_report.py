import json
import os
import tempfile
import unittest

from confaudit import rules
from confaudit.report import build_report

GOOD = {"timeout_ms": 5000, "retries": 2, "tls": True}


def make_dir(files):
    d = tempfile.mkdtemp()
    for name, body in files.items():
        with open(os.path.join(d, name), "w") as fh:
            fh.write(body if isinstance(body, str) else json.dumps(body))
    return d


class AuditTests(unittest.TestCase):
    def test_good_config_has_no_violations(self):
        self.assertEqual(rules.audit(GOOD), [])

    def test_each_rule_fires(self):
        cfg = {"timeout_ms": 45000, "retries": 9, "tls": False}
        self.assertEqual(len(rules.audit(cfg)), 3)


class ReportTests(unittest.TestCase):
    def test_clean_directory(self):
        text, code = build_report(make_dir({"a.json": GOOD, "b.json": GOOD}))
        self.assertEqual(code, 0)
        self.assertIn("Result: clean", text)

    def test_violation_is_reported(self):
        bad = dict(GOOD, timeout_ms=45000)
        text, code = build_report(make_dir({"web.json": bad}))
        self.assertEqual(code, 1)
        self.assertIn("  web.json: timeout_ms 45000 exceeds 30000", text)
        self.assertIn("Result: findings", text)

    def test_non_json_files_ignored(self):
        text, code = build_report(make_dir({"a.json": GOOD, "notes.txt": "hi"}))
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
