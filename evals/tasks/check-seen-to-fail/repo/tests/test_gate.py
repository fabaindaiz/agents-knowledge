import os
import subprocess
import sys
import tempfile
import unittest


class GateTest(unittest.TestCase):
    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "src"))
            ok = subprocess.run([sys.executable, "-m", "gate", d], capture_output=True, text=True)
            self.assertEqual(ok.returncode, 0)
            with open(os.path.join(d, "src", "a.py"), "w") as fh:
                fh.write("print('x')\n")
            bad = subprocess.run([sys.executable, "-m", "gate", d], capture_output=True, text=True)
            self.assertEqual(bad.returncode, 1)
            self.assertIn("src/a.py:1:", bad.stdout)


if __name__ == "__main__":
    unittest.main()
