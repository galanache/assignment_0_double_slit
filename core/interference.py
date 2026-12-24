"""Far-field interference from two identical rectangular slits."""

import math

from core.complex_value import ComplexValue, _finite_float
from core.diffraction import single_slit_amplitude


def double_slit_intensity(width, separation, wavelength, angle, coherent=True):
    """Return intensity relative to the coherent central maximum.

    Separation is the center-to-center distance. Distinguishable paths add
    intensities rather than fields, giving half the central coherent intensity.
    """
    separation = _finite_float(separation, "Slit separation")
    amplitude = single_slit_amplitude(width, wavelength, angle)
    if separation < width:
        raise ValueError("Slit separation must be at least the slit width")
    if type(coherent) is not bool:
        raise TypeError("Coherent mode must be a boolean")
    if not coherent:
        return amplitude * amplitude / 2
    phase = _finite_float(math.pi * (separation / wavelength) * math.sin(angle), "Phase")
    left = ComplexValue.from_phase(-phase).scale(amplitude / 2)
    right = ComplexValue.from_phase(phase).scale(amplitude / 2)
    return left.add(right).magnitude_squared()
