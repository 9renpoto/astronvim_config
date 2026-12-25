import unittest

from locked import differences


class LockedTest(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(differences({"a": "1"}, {"a": "1"}), [])

    def test_drift(self):
        self.assertEqual(
            differences({"a": "1", "b": "2"}, {"a": "3", "c": "4"}),
            ["a: expected 1, found 3", "b: expected 2, found missing",
             "c: expected missing, found 4"],
        )
