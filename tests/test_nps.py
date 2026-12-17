import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "apps"))
from nps import nps  # noqa: E402


class Nps(unittest.TestCase):
    def test_mixed(self):
        self.assertEqual(nps([10, 9, 8, 7, 3]), 20)  # 2 promoters, 1 detractor, 5 answers

    def test_passives_only_is_zero(self):
        self.assertEqual(nps([7, 8]), 0)

    def test_rejects_out_of_range_and_empty(self):
        for bad in ([11], []):
            with self.assertRaises(ValueError):
                nps(bad)


if __name__ == "__main__":
    unittest.main()
