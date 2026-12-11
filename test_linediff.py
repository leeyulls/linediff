import unittest
from linediff import diff_texts


class TestLineDiff(unittest.TestCase):
    def test_identical(self):
        self.assertEqual(diff_texts("a\nb\n", "a\nb\n"), "")

    def test_changed_line(self):
        res = diff_texts("fee: 100\n", "fee: 200\n", "a.txt", "b.txt")
        self.assertIn("-fee: 100", res)
        self.assertIn("+fee: 200", res)


if __name__ == "__main__":
    unittest.main()
