import math
import numbers
from typing import Union

Numeric = Union[int, float]


def _validate_positive_real(value: object, name: str = "value") -> None:
    """Validate that value is a positive real number (non-bool)."""
    if not (isinstance(value, numbers.Real) and not isinstance(value, bool)):
        raise TypeError(f"{name} must be a numeric real type (int/float).")
    if value <= 0:
        raise ValueError(f"{name} must be greater than 0 for logarithms.")


def _validate_base(base: object) -> None:
    """Validate that base is a positive real number not equal to 1."""
    if not (isinstance(base, numbers.Real) and not isinstance(base, bool)):
        raise TypeError("base must be a numeric real type (int/float).")
    if base <= 0:
        raise ValueError("base must be greater than 0.")
    if base == 1:
        raise ValueError("base cannot be 1.")


def log10(x: Numeric) -> float:
    """Return log base 10 of x.

    Args:
        x: Numeric greater than 0.

    Returns:
        log10(x) as a float.

    Raises:
        TypeError: If x is not numeric.
        ValueError: If x <= 0.
        RuntimeError: For other unexpected arithmetic errors.
    """
    _validate_positive_real(x, "x")
    try:
        return math.log10(x)
    except Exception as exc:
        raise RuntimeError(f"Failed to compute log10: {exc}") from exc


def log2(x: Numeric) -> float:
    """Return log base 2 of x.

    Args:
        x: Numeric greater than 0.

    Returns:
        log2(x) as a float.

    Raises:
        TypeError: If x is not numeric.
        ValueError: If x <= 0.
        RuntimeError: For other unexpected arithmetic errors.
    """
    _validate_positive_real(x, "x")
    try:
        return math.log2(x)
    except Exception as exc:
        raise RuntimeError(f"Failed to compute log2: {exc}") from exc


def log_base(x: Numeric, base: Numeric) -> float:
    """Return logarithm of x with the specified base.

    Args:
        x: Numeric greater than 0.
        base: Base for the logarithm (positive and not equal to 1).

    Returns:
        log_base(x, base) as a float.

    Raises:
        TypeError: If x or base is not numeric.
        ValueError: If x <= 0 or base <= 0 or base == 1.
        RuntimeError: For other unexpected arithmetic errors.
    """
    _validate_positive_real(x, "x")
    _validate_base(base)
    try:
        # math.log with 2 args computes log base `base`
        return math.log(x, base)
    except Exception as exc:
        raise RuntimeError(f"Failed to compute log with base {base}: {exc}") from exc


__all__ = ["log10", "log2", "log_base"]
