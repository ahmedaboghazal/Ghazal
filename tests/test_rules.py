import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "MEPTools.extension", "lib"))

from meptools.rules import has_slab, lavatory_problems, levels_crossed, nearest, sleeve_size


class RulesTest(unittest.TestCase):
    def test_sleeve_size(self):
        self.assertEqual(sleeve_size(" rwp "), 160)
        self.assertIsNone(sleeve_size("CWS"))
        self.assertIsNone(sleeve_size(None))

    def test_levels_crossed(self):
        levels = [("First", 13), ("Ground", 0), ("Roof", 26)]
        self.assertEqual(levels_crossed(20, -1, levels), ["Ground", "First"])
        self.assertEqual(levels_crossed(0, 13, levels), [])

    def test_has_slab(self):
        self.assertTrue(has_slab("01-FF"))
        self.assertFalse(has_slab("Site"))

    def test_nearest(self):
        self.assertEqual(nearest([(200, "far"), (150, "near")], 400), "near")
        self.assertIsNone(nearest([(500, "far")], 400))
        self.assertIsNone(nearest([], 400))

    def test_lavatory_problems(self):
        self.assertEqual(lavatory_problems(-75, 75), [])
        self.assertEqual(lavatory_problems(-90, 60), ["off centre by 15"])
        self.assertEqual(lavatory_problems(-100, 100), ["spacing 200, expected 150"])


if __name__ == "__main__":
    unittest.main()
