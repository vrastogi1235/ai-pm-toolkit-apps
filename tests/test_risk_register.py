import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "apps"))
from risk_register import rank  # noqa: E402


class RiskRegister(unittest.TestCase):
    def test_sorted_and_levelled(self):
        out = rank([{"risk": "a", "likelihood": 2, "impact": 2}, {"risk": "b", "likelihood": 4, "impact": 5}])
        self.assertEqual([r["risk"] for r in out], ["b", "a"])
        self.assertEqual([r["level"] for r in out], ["High", "Low"])

    def test_rejects_out_of_range(self):
        with self.assertRaises(ValueError):
            rank([{"risk": "x", "likelihood": 6, "impact": 1}])


if __name__ == "__main__":
    unittest.main()
