import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "apps"))
from latency_budget import check  # noqa: E402

STEPS = [{"name": "retrieve", "p50": 80, "p95": 200}, {"name": "model", "p50": 900, "p95": 2500}]


class LatencyBudget(unittest.TestCase):
    def test_over_budget_names_slowest_step(self):
        r = check(STEPS, 2000)
        self.assertEqual((r["p50"], r["p95_bound"]), (980, 2700))
        self.assertTrue(r["over"])
        self.assertEqual(r["slowest"], "model")

    def test_within_budget(self):
        self.assertFalse(check(STEPS, 3000)["over"])


if __name__ == "__main__":
    unittest.main()
