"""Complex amplitudes implemented without Python's built-in complex type."""

import math


def _finite_float(value: int | float, name: str) -> float:
    """Return a finite real number or raise a clear validation error."""
    if type(value) not in (int, float):
        raise TypeError(f"{name} must be a real number")
    try:
        number = float(value)
    except OverflowError as error:
        raise ValueError(f"{name} must be finite") from error
    if not math.isfinite(number):
        raise ValueError(f"{name} must be finite")
    return number


class ComplexValue:
    """Represent a finite complex amplitude as a real and imaginary component."""

    def __init__(self, real: int | float, imaginary: int | float):
        """Create an amplitude from its Cartesian components."""
        self._real = _finite_float(real, "Real component")
        self._imaginary = _finite_float(imaginary, "Imaginary component")

    @property
    def real(self) -> float:
        """Return the real component."""
        return self._real

    @property
    def imaginary(self) -> float:
        """Return the imaginary component."""
        return self._imaginary

    def add(self, other: "ComplexValue") -> "ComplexValue":
        """Return the componentwise sum of two amplitudes."""
        if not isinstance(other, ComplexValue):
            raise TypeError("Expected a ComplexValue")
        return ComplexValue(self.real + other.real, self.imaginary + other.imaginary)

    def scale(self, factor: int | float) -> "ComplexValue":
        """Multiply both components by a real scalar."""
        scalar = _finite_float(factor, "Scale factor")
        return ComplexValue(self.real * scalar, self.imaginary * scalar)

    def magnitude_squared(self) -> float:
        """Return the squared magnitude, used for relative light intensity."""
        result = self.real * self.real + self.imaginary * self.imaginary
        return _finite_float(result, "Squared magnitude")

    @classmethod
    def from_phase(cls, radians: int | float) -> "ComplexValue":
        """Construct the unit amplitude at the specified phase in radians."""
        phase = _finite_float(radians, "Phase")
        return cls(math.cos(phase), math.sin(phase))
