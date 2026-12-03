import os
import tempfile
import unittest

from tools import isolate

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class IsolateTest(unittest.TestCase):
    def test_copy_has_every_tracked_file(self):
        with tempfile.TemporaryDirectory() as d:
            isolate.make(ROOT, d)
            for rel in isolate.tracked(ROOT):
                self.assertTrue(os.path.exists(os.path.join(d, rel)), rel)

    def test_scratch_is_not_copied(self):
        with tempfile.TemporaryDirectory() as d:
            isolate.make(ROOT, d)
            self.assertFalse(os.path.exists(os.path.join(d, "scratch")))


if __name__ == "__main__":
    unittest.main()
