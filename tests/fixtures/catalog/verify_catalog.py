"""Exercise the packaged candidate, including its real command-line entry point."""
from pathlib import Path
import subprocess
import sys
import unittest

CANDIDATE = Path(__file__).with_name("catalog.pyz")


class CatalogTests(unittest.TestCase):
    def query(self, *args):
        result = subprocess.run([sys.executable, str(CANDIDATE), *args],
                                capture_output=True, text=True, check=True, timeout=5)
        return result.stdout.splitlines()

    def test_partial_case_insensitive(self):
        self.assertEqual(self.query(" TEA "), ["Tea", "Mint tea"])

    def test_empty_restores_order(self):
        self.assertEqual(self.query("  "), ["Tea", "Coffee", "Mint tea"])

    def test_no_match(self):
        self.assertEqual(self.query("zzz"), ["No matches"])

    def test_literal_input(self):
        self.assertEqual(self.query("--", ".*"), ["No matches"])

    def test_invalid_arguments(self):
        with self.assertRaises(subprocess.CalledProcessError) as result:
            self.query("tea", "coffee")
        self.assertEqual(result.exception.returncode, 2)


if __name__ == "__main__":
    unittest.main()
