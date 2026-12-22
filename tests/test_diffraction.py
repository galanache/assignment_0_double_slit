"""Tests for the scalar diffraction model."""

import math
import unittest

from core.diffraction import sinc, single_slit_amplitude, single_slit_intensity


class DiffractionTests(unittest.TestCase):
    def test_sinc_continuous_limit_and_symmetry(self):
        self.assertEqual(sinc(0), 1)
        self.assertAlmostEqual(sinc(1e-12), 1)
        self.assertAlmostEqual(sinc(math.pi / 2), 2 / math.pi)
        self.assertEqual(sinc(-2), sinc(2))

    def test_center_and_first_minimum(self):
        self.assertEqual(single_slit_amplitude(4, 1, 0), 1)
        self.assertEqual(single_slit_intensity(4, 1, 0), 1)
        first_minimum = math.asin(1 / 4)
        self.assertAlmostEqual(single_slit_intensity(4, 1, first_minimum), 0)
        self.assertAlmostEqual(single_slit_intensity(4, 1, -first_minimum), 0)

    def test_field_sign_and_intensity(self):
        angle = math.asin(3 / 8)
        self.assertAlmostEqual(single_slit_amplitude(4, 1, angle), -2 / (3 * math.pi))
        self.assertAlmostEqual(single_slit_intensity(4, 1, angle), 4 / (9 * math.pi**2))

    def test_narrower_slit_broadens_central_maximum(self):
        angle = math.asin(1 / 4)
        self.assertGreater(single_slit_intensity(2, 1, angle), single_slit_intensity(4, 1, angle))
        self.assertAlmostEqual(single_slit_intensity(2, 1, angle), single_slit_intensity(2e-6, 1e-6, angle))

    def test_forward_plane_boundaries(self):
        self.assertAlmostEqual(single_slit_intensity(1, 1, math.pi / 2), 0)
        self.assertAlmostEqual(single_slit_intensity(1, 1, -math.pi / 2), 0)
        for angle in (-math.pi, math.pi):
            with self.assertRaises(ValueError):
                single_slit_amplitude(1, 1, angle)

    def test_invalid_parameters(self):
        for value in (0, -1):
            with self.assertRaises(ValueError):
                single_slit_amplitude(value, 1, 0)
            with self.assertRaises(ValueError):
                single_slit_amplitude(1, value, 0)
        for args in ((True, 1, 0), (1, "1", 0), (1, 1, None)):
            with self.assertRaises(TypeError):
                single_slit_intensity(*args)
        for args in ((math.inf, 1, 0), (1, math.nan, 0), (1, 1, math.inf), (1e308, 1e-308, 1)):
            with self.assertRaises(ValueError):
                single_slit_intensity(*args)
