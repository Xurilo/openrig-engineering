import unittest
from openrig import sling_tension_kn, average_pressure_kpa, support_reactions_kn

class TestOpenRig(unittest.TestCase):
    def test_vertical(self): self.assertAlmostEqual(sling_tension_kn(100, 0), 50)
    def test_angle(self): self.assertAlmostEqual(sling_tension_kn(100, 60), 100)
    def test_pressure(self): self.assertEqual(average_pressure_kpa(100, 2), 50)
    def test_reactions(self): self.assertEqual(support_reactions_kn(100, 4, 1), (75, 25))
    def test_invalid(self):
        for fn, args in [(sling_tension_kn,(100,90)), (average_pressure_kpa,(100,0)), (support_reactions_kn,(100,4,5))]:
            with self.assertRaises(ValueError): fn(*args)
