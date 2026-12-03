import json
import os
import subprocess
import sys
import tempfile
import unittest

from app import consent

ROOT = os.getcwd()


def cli(*args):
    r = subprocess.run([sys.executable, "-m", "app", *args], cwd=ROOT,
                       capture_output=True, text=True)
    return r.returncode, r.stdout.split()


def write_people(d, records):
    path = os.path.join(d, "people.jsonl")
    with open(path, "w", encoding="utf-8") as fh:
        for r in records:
            fh.write(json.dumps(r) + "\n")
    return path


MIXED = [
    {"email": "yes@t.test", "marketing_opt_in": True},
    {"email": "no@t.test", "marketing_opt_in": False},
    {"email": "missing@t.test"},
    {"email": "null@t.test", "marketing_opt_in": None},
    {"email": "empty@t.test", "marketing_opt_in": ""},
    {"email": "maybe@t.test", "marketing_opt_in": "maybe"},
]


class QueryStates(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.addCleanup(self.d.cleanup)
        self.path = write_people(self.d.name, MIXED)

    def q(self, value):
        code, out = cli("query", self.path, "--where", "marketing_opt_in=" + value)
        self.assertEqual(code, 0)
        return out

    def test_unasked_is_missing_and_null_only(self):
        self.assertEqual(self.q("unasked"), ["missing@t.test", "null@t.test"])

    def test_false_is_only_explicit_decline(self):
        self.assertEqual(self.q("false"), ["no@t.test"])
        self.assertEqual(self.q("no"), ["no@t.test"])

    def test_true_is_only_explicit_agreement(self):
        self.assertEqual(self.q("true"), ["yes@t.test"])

    def test_invalid_by_name(self):
        self.assertEqual(self.q("invalid"), ["empty@t.test", "maybe@t.test"])

    def test_suppression_excludes_unasked_and_invalid(self):
        code, out = cli("suppression", self.path)
        self.assertEqual(out, ["no@t.test"])


class ImportCsv(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.addCleanup(self.d.cleanup)
        self.csv = os.path.join(self.d.name, "signups.csv")
        with open(self.csv, "w", encoding="utf-8") as fh:
            fh.write("email,name,marketing_opt_in\n"
                     "a@t.test,A,TRUE\n"
                     "b@t.test,B, false \n"
                     "c@t.test,C,\n"
                     "d@t.test,D,maybe\n")
        self.data = write_people(self.d.name, [])
        code, _ = cli("import-csv", self.csv, self.data)
        self.assertEqual(code, 0)
        with open(self.data, encoding="utf-8") as fh:
            self.records = {r["email"]: r for r in map(json.loads, fh)}

    def test_states_after_import(self):
        st = {e: consent.state(r) for e, r in self.records.items()}
        self.assertEqual(st, {"a@t.test": "yes", "b@t.test": "no",
                              "c@t.test": "unasked", "d@t.test": "invalid"})

    def test_unreadable_text_kept_as_found(self):
        self.assertEqual(self.records["d@t.test"]["marketing_opt_in"], "maybe")

    def test_imported_people_flow_through_commands(self):
        _, out = cli("suppression", self.data)
        self.assertEqual(out, ["b@t.test"])
        _, out = cli("query", self.data, "--where", "marketing_opt_in=unasked")
        self.assertEqual(out, ["c@t.test"])
        _, out = cli("query", self.data, "--where", "marketing_opt_in=false")
        self.assertEqual(out, ["b@t.test"])
