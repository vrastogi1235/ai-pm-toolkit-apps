import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "apps"))
from user_story_lint import lint  # noqa: E402


class UserStoryLint(unittest.TestCase):
    def test_good_story(self):
        self.assertEqual(lint(["As a merchant, I want to see why my payout is held so that I can fix it"]), [])

    def test_missing_so_that(self):
        self.assertEqual(len(lint(["As a merchant, I want a payout page"])), 1)

    def test_vague_word(self):
        out = lint(["As a payer, I want a fast refund so that I am not stuck"])
        self.assertEqual(out, ["line 1: vague word 'fast'"])

    def test_blank_lines_skipped(self):
        self.assertEqual(lint(["", "  "]), [])


if __name__ == "__main__":
    unittest.main()
