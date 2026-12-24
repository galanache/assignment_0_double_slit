"""Far-field interference from two identical rectangular slits."""

import math

from complex_value import ComplexValue, _finite_float
from diffraction import single_slit_amplitude


def double_slit_intensity(slit_width, slit_separation_length, wavelength, angle, coherent=True):
    """Return intensity relative to the coherent central maximum.
    Separation is the center-to-center distance. Distinguishable paths add
    intensities rather than fields, giving half the central coherent intensity.
    """
    slit_separation_length = _finite_float(slit_separation_length, "Slit separation")
    amplitude = single_slit_amplitude(slit_width, wavelength, angle)
    if slit_separation_length < slit_width:
        raise ValueError("Slit separation must be at least the slit width")
    if type(coherent) is not bool:
        raise TypeError("Coherent mode must be a boolean")
    if not coherent:
        return amplitude * amplitude / 2
    phase = _finite_float(math.pi * (slit_separation_length / wavelength) * math.sin(angle), "Phase")
    left = ComplexValue.from_phase(-phase).scale(amplitude / 2)
    right = ComplexValue.from_phase(phase).scale(amplitude / 2)
    return left.add(right).magnitude_squared()
