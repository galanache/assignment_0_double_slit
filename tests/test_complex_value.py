"""Unit tests for the standalone complex amplitude implementation."""

import math
import unittest

from core.complex_value import ComplexValue


class TestComplexValue(unittest.TestCase):
    def test_components_and_properties(self):
        amplitude = ComplexValue(3, -2.5)
        self.assertEqual(amplitude.real, 3.0)
        self.assertEqual(amplitude.imaginary, -2.5)
        with self.assertRaises(AttributeError):
            amplitude.real = 0
        with self.assertRaises(AttributeError):
            amplitude.imaginary = 0

    def test_add_and_scale_create_new_values(self):
        left = ComplexValue(1, -3)
        right = ComplexValue(2, 4)
        total = left.add(right)
        scaled = total.scale(-2)
        self.assertEqual((total.real, total.imaginary), (3, 1))
        self.assertEqual((scaled.real, scaled.imaginary), (-6, -2))
        self.assertEqual((left.real, left.imaginary), (1, -3))
        self.assertEqual((right.real, right.imaginary), (2, 4))

    def test_squared_magnitude_and_zero(self):
        self.assertEqual(ComplexValue(3, -4).magnitude_squared(), 25)
        self.assertEqual(ComplexValue(0, 0).magnitude_squared(), 0)

    def test_phase_and_interference(self):
        in_phase = ComplexValue.from_phase(0)
        opposite_phase = ComplexValue.from_phase(math.pi)
        quarter_phase = ComplexValue.from_phase(math.pi / 2)
        self.assertAlmostEqual(in_phase.add(in_phase).magnitude_squared(), 4)
        self.assertAlmostEqual(in_phase.add(opposite_phase).magnitude_squared(), 0)
        self.assertAlmostEqual(quarter_phase.real, 0)
        self.assertAlmostEqual(quarter_phase.imaginary, 1)
        self.assertAlmostEqual(quarter_phase.magnitude_squared(), 1)

    def test_invalid_component_types(self):
        for invalid in [True, "4", None, 2j]:
            with self.subTest(value=invalid):
                with self.assertRaises(TypeError):
                    ComplexValue(invalid, 0)
                with self.assertRaises(TypeError):
                    ComplexValue(0, invalid)

    def test_invalid_component_values(self):
        for invalid in [math.inf, -math.inf, math.nan, 10**400]:
            with self.subTest(value=invalid):
                with self.assertRaises(ValueError):
                    ComplexValue(invalid, 0)
                with self.assertRaises(ValueError):
                    ComplexValue(0, invalid)

    def test_invalid_operation_inputs(self):
        amplitude = ComplexValue(1, 0)
        with self.assertRaises(TypeError):
            amplitude.add(3)
        with self.assertRaises(TypeError):
            amplitude.scale(False)
        with self.assertRaises(ValueError):
            amplitude.scale(math.inf)
        with self.assertRaises(TypeError):
            ComplexValue.from_phase("0")
        with self.assertRaises(ValueError):
            ComplexValue.from_phase(math.nan)

    def test_overflow_is_rejected(self):
        large = ComplexValue(1e308, 0)
        with self.assertRaises(ValueError):
            large.add(large)
        with self.assertRaises(ValueError):
            large.scale(2)
        with self.assertRaises(ValueError):
            large.magnitude_squared()
