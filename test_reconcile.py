import unittest

from reconcile import read, unassigned


class Returns(unittest.TestCase):
    def test_empty_duct_is_quiet(self):
        self.assertEqual(list(unassigned([
            dict(hall="demo", address="A02", units_out="0", return_litres="0")
        ])), [])

    def test_unmatched_returns(self):
        self.assertEqual(read(), [("AMS-6", "B04"), ("AMS-6", "C17")])
