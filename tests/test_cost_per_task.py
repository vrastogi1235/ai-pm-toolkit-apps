import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "apps"))
from cost_per_task import cost  # noqa: E402


class CostPerTask(unittest.TestCase):
    def test_known_value(self):
        per_task, monthly = cost(2000, 500, 3, 15, 10000)
        self.assertAlmostEqual(per_task, 0.0135)
        self.assertAlmostEqual(monthly, 135)

    def test_retries_scale_cost(self):
        self.assertAlmostEqual(cost(1000, 0, 1, 0, 1, 0.5)[0], 0.0015)

    def test_rejects_negative(self):
        with self.assertRaises(ValueError):
            cost(-1, 0, 1, 1, 1)


if __name__ == "__main__":
    unittest.main()
