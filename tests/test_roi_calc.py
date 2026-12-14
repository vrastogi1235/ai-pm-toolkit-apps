import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "apps"))
from roi_calc import payback  # noqa: E402


class RoiCalc(unittest.TestCase):
    def test_payback_months(self):
        self.assertAlmostEqual(payback(60000, 15000, 5000), 6.0)

    def test_run_cost_above_benefit_never_pays_back(self):
        self.assertIsNone(payback(1000, 500, 500))


if __name__ == "__main__":
    unittest.main()
