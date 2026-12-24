import math
import unittest

from core.diffraction import single_slit_intensity
from core.interference import double_slit_intensity
from core.screen import screen_intensity


class ScreenTests(unittest.TestCase):
    def test_positions_and_single_slit_reference(self):
        profile = screen_intensity(1, 1, 10, 4, 4)
        self.assertEqual([x for x, _ in profile], [-3, -1, 1, 3])
        for x, intensity in profile:
            self.assertAlmostEqual(intensity, single_slit_intensity(1, 1, math.atan(x / 10)))
        self.assertAlmostEqual(profile[0][1], profile[-1][1])
        self.assertEqual(screen_intensity(1, 1, 3, 4, 1), [(0, 1)])

    def test_modes_match_field_models(self):
        for mode, coherent in (("coherent", True), ("distinguishable", False)):
            profile = screen_intensity(1, 1, 10, 3, 5, mode, 4)
            self.assertEqual(len(profile), 5)
            self.assertEqual(profile[2], (0, 1 if coherent else 0.5))
            for x, intensity in profile:
                self.assertAlmostEqual(intensity, double_slit_intensity(1, 4, 1, math.atan2(x, 10), coherent))
                self.assertGreaterEqual(intensity, 0)

    def test_invalid_screen_inputs(self):
        for distance, half_width in ((0, 1), (1, 0), (-1, 1), (1, math.inf)):
            with self.assertRaises(ValueError):
                screen_intensity(1, 1, distance, half_width, 4)
        for bins in (False, 1.5, "2"):
            with self.assertRaises(TypeError):
                screen_intensity(1, 1, 10, 3, bins)
        for bins in (0, 100_001):
            with self.assertRaises(ValueError):
                screen_intensity(1, 1, 10, 3, bins)
        with self.assertRaises(ValueError):
            screen_intensity(1, 1, 10, 3, 4, "bad")
        with self.assertRaises(TypeError):
            screen_intensity(1, 1, 10, 3, 4, "coherent")
        with self.assertRaises(ValueError):
            screen_intensity(0, 1, 10, 3, 4)
