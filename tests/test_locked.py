import unittest

from locked import differences, lock_differences


class LockedTest(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(differences({"a": "1"}, {"a": "1"}), [])

    def test_drift(self):
        self.assertEqual(
            differences({"a": "1", "b": "2"}, {"a": "3", "c": "4"}),
            ["a: expected 1, found 3", "b: expected 2, found missing",
             "c: expected missing, found 4"],
        )

    def test_branch_drift(self):
        before = {"a": {"branch": "main", "commit": "1"}}
        after = {"a": {"branch": "next", "commit": "1"}}
        self.assertEqual(lock_differences(before, after),
                         ["lockfile a: expected main@1, found next@1"])
