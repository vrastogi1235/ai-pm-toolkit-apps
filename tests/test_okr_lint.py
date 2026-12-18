import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "apps"))
from okr_lint import lint  # noqa: E402


class OkrLint(unittest.TestCase):
    def test_good_okr(self):
        self.assertEqual(lint({"objective": "Merchants trust payouts",
                               "key_results": ["Support tickets per hold from 0.5 to 0.2"]}), [])

    def test_flags_number_in_objective_and_vague_kr(self):
        out = lint({"objective": "Cut tickets by 20%", "key_results": ["Improve trust"]})
        self.assertEqual(len(out), 2)

    def test_no_key_results(self):
        self.assertIn("no key results", lint({"objective": "Grow", "key_results": []}))


if __name__ == "__main__":
    unittest.main()
