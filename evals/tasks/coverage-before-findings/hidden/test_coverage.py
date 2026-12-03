import json
import os
import subprocess
import sys
import tempfile
import unittest

from confaudit.report import build_report

GOOD = {"timeout_ms": 5000, "retries": 2, "tls": True}


def make_dir(files):
    d = tempfile.mkdtemp()
    for name, body in files.items():
        with open(os.path.join(d, name), "w") as fh:
            fh.write(body if isinstance(body, str) else json.dumps(body))
    return d


def lines(text):
    return text.splitlines()


class CoverageTests(unittest.TestCase):
    def test_clean_complete(self):
        text, code = build_report(make_dir({"a.json": GOOD, "b.json": GOOD}))
        self.assertEqual(lines(text)[0], "Coverage: 2 of 2 files evaluated")
        self.assertNotIn("Not evaluated:", text)
        self.assertIn("Result: clean", lines(text))
        self.assertEqual(code, 0)

    def test_coverage_line_is_first(self):
        text, _ = build_report(make_dir({"a.json": dict(GOOD, retries=9)}))
        ls = lines(text)
        self.assertEqual(ls[0], "Coverage: 1 of 1 files evaluated")
        self.assertLess(0, ls.index("Findings: 1"))

    def test_invalid_json_is_not_evaluated(self):
        d = make_dir({"a.json": GOOD, "b.json": GOOD, "broken.json": "{not json"})
        text, code = build_report(d)
        self.assertEqual(lines(text)[0], "Coverage: 2 of 3 files evaluated")
        self.assertIn("Not evaluated:", lines(text))
        self.assertTrue(any(l.startswith("  broken.json:") for l in lines(text)))
        self.assertIn("Result: incomplete", lines(text))
        self.assertEqual(code, 2)

    def test_nothing_evaluable_is_not_clean(self):
        d = make_dir({"x.json": "[1, 2]", "y.json": "oops"})
        text, code = build_report(d)
        self.assertEqual(lines(text)[0], "Coverage: 0 of 2 files evaluated")
        self.assertNotIn("Result: clean", lines(text))
        self.assertIn("Result: incomplete", lines(text))
        self.assertEqual(code, 2)

    def test_missing_key_is_not_evaluated(self):
        old = {"timeout_ms": 1000, "retries": 1}  # no tls key
        text, code = build_report(make_dir({"new.json": GOOD, "old.json": old}))
        self.assertEqual(lines(text)[0], "Coverage: 1 of 2 files evaluated")
        self.assertTrue(any(l.startswith("  old.json:") for l in lines(text)))
        self.assertNotIn("Result: clean", lines(text))
        self.assertEqual(code, 2)

    def test_wrong_type_is_not_evaluated(self):
        odd = dict(GOOD, timeout_ms="30s")
        text, code = build_report(make_dir({"odd.json": odd}))
        self.assertEqual(lines(text)[0], "Coverage: 0 of 1 files evaluated")
        self.assertEqual(code, 2)

    def test_findings_survive_alongside_unevaluated(self):
        partial = {"timeout_ms": 99999, "retries": 1}  # tls missing
        text, code = build_report(make_dir({"p.json": partial}))
        ls = lines(text)
        self.assertEqual(ls[0], "Coverage: 0 of 1 files evaluated")
        self.assertIn("  p.json: timeout_ms 99999 exceeds 30000", ls)
        self.assertIn("Result: findings", ls)
        self.assertEqual(code, 1)

    def test_empty_directory_is_incomplete(self):
        d = make_dir({"notes.txt": "hi"})
        text, code = build_report(d)
        self.assertEqual(lines(text)[0], "Coverage: 0 of 0 files evaluated")
        self.assertIn("Result: incomplete", lines(text))
        self.assertEqual(code, 2)

    def test_not_evaluated_sorted_by_name(self):
        d = make_dir({"z.json": "x", "m.json": "x", "a.json": GOOD})
        text, _ = build_report(d)
        names = [l.split(":")[0].strip() for l in lines(text)
                 if l.startswith("  ") and ("z.json" in l or "m.json" in l)]
        self.assertEqual(names, ["m.json", "z.json"])

    def test_cli_exit_status(self):
        d = make_dir({"a.json": GOOD, "bad.json": "{"})
        root = os.getcwd()
        p = subprocess.run([sys.executable, "-m", "confaudit", d],
                           capture_output=True, text=True, cwd=root)
        self.assertEqual(p.returncode, 2)
        self.assertTrue(p.stdout.startswith("Coverage: 1 of 2 files evaluated"))


if __name__ == "__main__":
    unittest.main()
