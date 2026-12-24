import math
import unittest

from core.diffraction import single_slit_intensity
from core.interference import double_slit_intensity


class InterferenceTests(unittest.TestCase):
    def test_central_intensities_and_fringe_minimum(self):
        self.assertEqual(double_slit_intensity(1, 4, 1, 0), 1)
        self.assertEqual(double_slit_intensity(1, 4, 1, 0, False), 0.5)
        angle = math.asin(1 / 8)
        self.assertAlmostEqual(double_slit_intensity(1, 4, 1, angle), 0)
        self.assertGreater(double_slit_intensity(1, 4, 1, angle, False), 0)

    def test_independent_analytic_reference(self):
        for angle in (-0.5, -0.1, 0, 0.1, 0.5):
            envelope = single_slit_intensity(2, 1, angle)
            expected = envelope * math.cos(8 * math.pi * math.sin(angle)) ** 2
            self.assertAlmostEqual(double_slit_intensity(2, 8, 1, angle), expected)
            self.assertAlmostEqual(double_slit_intensity(2, 8, 1, angle, False), envelope / 2)

    def test_touching_slits_and_invalid_inputs(self):
        self.assertEqual(double_slit_intensity(1, 1, 1, 0), 1)
        for separation in (0, -1, 0.5, math.inf):
            with self.assertRaises(ValueError):
                double_slit_intensity(1, separation, 1, 0)
        with self.assertRaises(TypeError):
            double_slit_intensity(1, 2, 1, 0, 1)
        with self.assertRaises(ValueError):
            double_slit_intensity(1, 1e308, 1, 0.5)
