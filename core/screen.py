"""Sample a far-field intensity profile on a finite detection screen."""

import math

from complex_value import _finite_float
from diffraction import single_slit_intensity
from interference import double_slit_intensity


def screen_intensity(width, wavelength, distance, half_width, bins, mode="single", separation=None):
    """Return (position, intensity) pairs at the centers of equal-width bins.
    All lengths use the same units. The screen is perpendicular to the optical
    axis, at distance from the slits, and extends from -half_width to +half_width.
    """
    distance = _finite_float(distance, "Screen distance")
    half_width = _finite_float(half_width, "Screen half-width.")
    if distance <= 0 or half_width <= 0:
        raise ValueError("Screen dimensions must be positive.")
    if type(bins) is not int:
        raise TypeError("Bin count must be an integer.")
    if not 1 <= bins <= 100_000:
        raise ValueError("Bin count must be between 1 and 100000.")
    if mode not in ("single", "coherent", "distinguishable"):
        raise ValueError("Unknown slit mode.")

    result = []
    for index in range(bins):
        position = half_width * ((2 * index + 1) / bins - 1)
        angle = math.atan2(position, distance) # arctg function
        if mode == "single":
            intensity = single_slit_intensity(width, wavelength, angle)
        else:
            intensity = double_slit_intensity(width, separation, wavelength, angle, mode == "coherent")
        result.append((position, intensity))
    return result
