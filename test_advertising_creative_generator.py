import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import advertising_creative_generator as m
class AdTests(unittest.TestCase):
    def test_variations_use_different_angles(self):
        rows = m.variations("Parking", "Short transfer", 3)
        self.assertEqual(len({row["visual"] for row in rows}), 3)
        self.assertTrue(all(row["cta"] == "Request a quote" for row in rows))

    def test_banned_claims_and_bad_counts_are_rejected(self):
        with self.assertRaises(ValueError):
            m.variations("Parking", "Guaranteed lowest", 2)
        with self.assertRaises(ValueError):
            m.variations("Parking", "Short transfer", 0)
