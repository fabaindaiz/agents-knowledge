import os
import tempfile
import unittest

from gate.checks import no_print


class NoPrintTest(unittest.TestCase):
    def test_nested(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "src", "app", "x")
            os.makedirs(p)
            with open(os.path.join(p, "m.py"), "w") as fh:
                fh.write("a = 1\nprint(a)\n")
            self.assertEqual(no_print.run(d), ["src/app/x/m.py:2: print() in library code"])
