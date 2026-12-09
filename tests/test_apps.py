import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "apps"))
import eval_harness, feedback_miner, metrics_tree, prd_lint, rice_scorer, sample_size  # noqa: E402

EX = ROOT / "examples"


class Apps(unittest.TestCase):
    def test_rice_orders_by_score(self):
        names = [r["name"] for r in rice_scorer.rank(json.loads((EX / "rice.json").read_text()))]
        self.assertEqual(names[0], "Show status of held payouts")

    def test_rice_rejects_zero_effort(self):
        with self.assertRaises(ValueError):
            rice_scorer.score({"name": "x", "reach": 1, "impact": 1, "confidence": 1, "effort": 0})

    def test_sample_size_known_value(self):
        # 4% -> 5% at 80% power, alpha 0.05: textbook answer is about 6,700 per arm
        self.assertTrue(6500 < sample_size.sample_size(0.04, 0.01) < 6900)

    def test_sample_size_rejects_bad_rate(self):
        with self.assertRaises(ValueError):
            sample_size.sample_size(0.99, 0.05)

    def test_metrics_tree_flags_leaf_without_lever(self):
        out = metrics_tree.problems(json.loads((EX / "metrics_tree.json").read_text()))
        self.assertEqual(len(out), 1)
        self.assertIn("Checkout drop-off", out[0])

    def test_prd_lint(self):
        missing, empty = prd_lint.lint((EX / "prd.md").read_text())
        self.assertEqual(missing, ["Non-goals", "Risks", "Open questions"])
        self.assertEqual(empty, [])

    def test_feedback_miner(self):
        counts, unmatched = feedback_miner.mine((EX / "feedback.txt").read_text().splitlines())
        self.assertEqual((counts["support"], counts["pricing"], counts["refunds"], unmatched), (1, 1, 1, 1))

    def test_eval_harness_interval_contains_rate(self):
        r = eval_harness.evaluate(json.loads((EX / "golden.json").read_text()))
        self.assertEqual((r["passed"], r["total"]), (3, 4))
        self.assertTrue(r["low"] < r["rate"] < r["high"])


if __name__ == "__main__":
    unittest.main()
