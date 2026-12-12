import unittest

from bisect import first_failure


class BisectTest(unittest.TestCase):
    def test_first_failed_commit(self):
        rows = [
            {"commit": "a1", "passed": True},
            {"commit": "b2", "passed": True},
            {"commit": "c3", "passed": False},
            {"commit": "d4", "passed": False},
        ]
        self.assertEqual(first_failure(rows), "c3")

    def test_all_pass(self):
        self.assertIsNone(first_failure([{"commit": "a1", "passed": True}]))


if __name__ == "__main__":
    unittest.main()
