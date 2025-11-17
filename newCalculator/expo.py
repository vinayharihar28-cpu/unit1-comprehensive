import math
import numbers
from typing import Union

Numeric = Union[int, float]


def _validate_real(value: object, name: str = "value") -> None:
    """Ensure value is a real numeric (int/float) and not bool."""
    if not (isinstance(value, numbers.Real) and not isinstance(value, bool)):
        raise TypeError(f"{name} must be a numeric real type (int/float).")


def square(x: Numeric) -> Numeric:
    """Return x squared (x**2).

    Raises:
        TypeError: If x is not numeric.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_real(x, "x")
    try:
        return x * x
    except Exception as exc:
        raise RuntimeError(f"Failed to compute square: {exc}") from exc


def cube(x: Numeric) -> Numeric:
    """Return x cubed (x**3).

    Raises:
        TypeError: If x is not numeric.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_real(x, "x")
    try:
        return x * x * x
    except Exception as exc:
        raise RuntimeError(f"Failed to compute cube: {exc}") from exc


def power(x: Numeric, y: Numeric) -> Numeric:
    """Return x raised to the power y (x**y).

    Both parameters must be numeric real types; boolean values are rejected.

    Raises:
        TypeError: If x or y is not numeric.
        RuntimeError: For unexpected arithmetic errors (including overflow).
    """
    _validate_real(x, "x")
    _validate_real(y, "y")
    try:
        return x ** y
    except Exception as exc:
        raise RuntimeError(f"Failed to compute power: {exc}") from exc


def sqrt(x: Numeric) -> float:
    """Return the square root of x.

    Args:
        x: Numeric, must be >= 0.

    Returns:
        The square root as a float.

    Raises:
        TypeError: If x is not numeric.
        ValueError: If x is negative.
        RuntimeError: For other arithmetic errors.
    """
    _validate_real(x, "x")
    if x < 0:
        raise ValueError("sqrt requires a non-negative value.")
    try:
        return math.sqrt(x)
    except Exception as exc:
        raise RuntimeError(f"Failed to compute sqrt: {exc}") from exc


def cbrt(x: Numeric) -> float:
    """Return the cube root of x (handles negative values).

    Args:
        x: Numeric.

    Returns:
        The real cube root.

    Raises:
        TypeError: If x is not numeric.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_real(x, "x")
    try:
        # preserve sign for negative numbers
        return math.copysign(abs(x) ** (1.0 / 3.0), x)
    except Exception as exc:
        raise RuntimeError(f"Failed to compute cube root: {exc}") from exc


def nth_root(x: Numeric, n: int) -> float:
    """Return the nth root of x.

    Args:
        x: Numeric real value.
        n: Positive integer root order (n > 0).

    Returns:
        The real nth root. For even n, x must be non-negative; for odd n, negative x is allowed.

    Raises:
        TypeError: If x is not numeric or n is not an int.
        ValueError: If n <= 0 or if nth root is not real (even root of negative x).
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_real(x, "x")
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer (positive).")
    if n <= 0:
        raise ValueError("n must be a positive integer.")
    if x < 0 and n % 2 == 0:
        raise ValueError("Even-order root of a negative number is not a real value.")
    try:
        # handle negative values for odd n
        if x < 0:
            return -((abs(x)) ** (1.0 / n))
        return x ** (1.0 / n)
    except Exception as exc:
        raise RuntimeError(f"Failed to compute nth root: {exc}") from exc


__all__ = ["square", "cube", "power", "sqrt", "cbrt", "nth_root"]