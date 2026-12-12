import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "apps"))
from prompt_compare import compare  # noqa: E402


class PromptCompare(unittest.TestCase):
    def test_small_improvement_is_not_significant(self):
        # 3 cases fixed, 1 broken: could easily be noise
        pairs = [(False, True)] * 3 + [(True, False)] + [(True, True)] * 20
        r = compare(pairs)
        self.assertEqual((r["gained"], r["lost"]), (3, 1))
        self.assertGreater(r["p"], 0.05)

    def test_large_consistent_improvement_is_significant(self):
        self.assertLess(compare([(False, True)] * 12)["p"], 0.01)

    def test_no_disagreement(self):
        self.assertEqual(compare([(True, True), (False, False)])["p"], 1.0)


if __name__ == "__main__":
    unittest.main()
