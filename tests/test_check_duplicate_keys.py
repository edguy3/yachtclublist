import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.check_duplicate_keys import find_duplicate_keys


class DuplicateKeyTests(unittest.TestCase):
    def test_reports_a_repeated_field_only_within_one_entry(self):
        text = (
            "- club:\n  name: Alpha\n  description: Old\n  burgee: a.png\n  description: New\n"
            "- club:\n  name: Beta\n  description: Blue\n"
        )
        self.assertEqual(find_duplicate_keys(text), [(5, "description", "Alpha")])


if __name__ == "__main__":
    unittest.main()
