import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "apps"))
from classifier_metrics import metrics, sweep  # noqa: E402


class ClassifierMetrics(unittest.TestCase):
    def test_counts_and_ratios(self):
        m = metrics([(True, True), (True, False), (False, True), (False, False)])
        self.assertEqual((m["tp"], m["fp"], m["fn"]), (1, 1, 1))
        self.assertAlmostEqual(m["precision"], 0.5)
        self.assertAlmostEqual(m["f1"], 0.5)

    def test_no_positive_predictions_gives_none(self):
        self.assertIsNone(metrics([(True, False)])["precision"])

    def test_higher_threshold_trades_recall_for_precision(self):
        data = [(True, 0.9), (True, 0.4), (False, 0.35), (False, 0.1)]
        out = sweep(data, [0.3, 0.5])
        self.assertGreater(out[0.5]["precision"], out[0.3]["precision"])
        self.assertLess(out[0.5]["recall"], out[0.3]["recall"])


if __name__ == "__main__":
    unittest.main()
