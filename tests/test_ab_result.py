import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "apps"))
from ab_result import ab_result  # noqa: E402


class AbResult(unittest.TestCase):
    def test_clear_win_is_significant(self):
        r = ab_result(400, 10000, 500, 10000)
        self.assertLess(r["p"], 0.01)
        self.assertGreater(r["low"], 0)

    def test_identical_arms_not_significant(self):
        r = ab_result(100, 1000, 100, 1000)
        self.assertAlmostEqual(r["p"], 1.0)
        self.assertAlmostEqual(r["diff"], 0)

    def test_rejects_bad_counts(self):
        with self.assertRaises(ValueError):
            ab_result(11, 10, 1, 10)


if __name__ == "__main__":
    unittest.main()
