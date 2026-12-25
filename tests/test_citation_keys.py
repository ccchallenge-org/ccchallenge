import unittest
from string import ascii_lowercase

from backend.services.citation_keys import citation_suffix, next_citation_key


BASE = "Manoharan2026"
FULL = set(["", *ascii_lowercase[1:]])


class CitationKeyTests(unittest.TestCase):
    def test_no_conflict(self):
        self.assertIsNone(next_citation_key(BASE, set()))

    def test_base_availability(self):
        self.assertEqual(next_citation_key(BASE, {"b"}), BASE)

    def test_existing_gap(self):
        self.assertEqual(next_citation_key(BASE, FULL - {"c"}), BASE + "c")

    def test_26th_key_exhaustion(self):
        self.assertEqual(next_citation_key(BASE, FULL), BASE + "aa")

    def test_multiletter_collision(self):
        self.assertEqual(next_citation_key(BASE, FULL | {"aa"}), BASE + "ab")

    def test_multiletter_gap(self):
        self.assertEqual(next_citation_key(BASE, FULL | {"aa", "ac"}), BASE + "ab")

    def test_all_two_letter_suffixes(self):
        used = FULL | {a + b for a in ascii_lowercase for b in ascii_lowercase}
        self.assertEqual(next_citation_key(BASE, used), BASE + "aaa")

    def test_suffix_recognition(self):
        for suffix in ("", "b", "z", "aa", "zz", "aaa"):
            self.assertEqual(citation_suffix(BASE, BASE + suffix), suffix)
        for suffix in ("2", "_aa", "A", "å", "a2"):
            self.assertIsNone(citation_suffix(BASE, BASE + suffix))
        self.assertIsNone(citation_suffix(BASE, "Other2026aa"))


if __name__ == "__main__":
    unittest.main()
