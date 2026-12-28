import os
import re
import unittest

from main import ENTRY

HERE = os.path.dirname(os.path.abspath(__file__))


class TestEntry(unittest.TestCase):
    def test_one_sentence(self):
        self.assertIn(ENTRY[-1], ".!?")
        body = re.sub(r"\d{1,2}:\d{2}", "", ENTRY[:-1])
        self.assertNotRegex(body, r"[.!?]")

    def test_length(self):
        self.assertGreaterEqual(len(ENTRY), 1)
        self.assertLessEqual(len(ENTRY), 280)

    def test_first_person(self):
        self.assertRegex(ENTRY, r"\b(I|my|me)\b")

    def test_entry_file_matches(self):
        with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
            self.assertEqual(f.read().strip(), ENTRY)


if __name__ == "__main__":
    unittest.main()
