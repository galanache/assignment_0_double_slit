"""Scalar far-field diffraction by a single rectangular slit."""

import math

from complex_value import _finite_float


def sinc(value: float) -> float:
    """Return sin(value)/value, with its continuous limit at zero."""
    value = _finite_float(value, "Sin(x)/x argument")
    if value == 0:
        return 1.0
    return math.sin(value) / value


def single_slit_amplitude(slit_width: float, wavelength: float, angle: float) -> float:
    """Return normalized Fraunhofer field amplitude at angle (radians).
    Width and wavelength must be positive and expressed in the same units.
    Only the forward half-plane, from -pi/2 to pi/2, is modeled.
    """
    slit_width = _finite_float(slit_width, "Slit width")
    wavelength = _finite_float(wavelength, "Wavelength")
    angle = _finite_float(angle, "Angle")
    if slit_width <= 0:
        raise ValueError("Slit width must be positive.")
    if wavelength <= 0:
        raise ValueError("Wavelength must be positive.")
    if abs(angle) > math.pi / 2:
        raise ValueError("Angle must be within the forward half-plane.")
    phase = math.pi * ((slit_width / wavelength) * math.sin(angle))
    return sinc(phase)


def single_slit_intensity(width: float, wavelength: float, angle: float) -> float:
    """Return relative intensity, normalized to one at the central maximum."""
    amplitude = single_slit_amplitude(width, wavelength, angle)
    return amplitude * amplitude
