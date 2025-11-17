import numbers
from typing import Union

Numeric = Union[int, float]


def _validate_numbers(a: object, b: object) -> None:
    """Validate that both a and b are numeric Real types (int/float) and not bool.

    Raises:
        TypeError: If either a or b is not a numeric real value.
    """
    if not (isinstance(a, numbers.Real) and not isinstance(a, bool)):
        raise TypeError("First parameter must be a numeric type (int/float).")
    if not (isinstance(b, numbers.Real) and not isinstance(b, bool)):
        raise TypeError("Second parameter must be a numeric type (int/float).")


def add(a: Numeric, b: Numeric) -> Numeric:
    """Return the sum of a and b.

    Args:
        a: First numeric operand.
        b: Second numeric operand.

    Returns:
        The numeric sum a + b.

    Raises:
        TypeError: If either operand is not a numeric type.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_numbers(a, b)
    try:
        return a + b
    except Exception as exc:
        raise RuntimeError(f"Failed to add values: {exc}") from exc


def subtract(a: Numeric, b: Numeric) -> Numeric:
    """Return the difference a - b.

    Raises:
        TypeError: If either operand is not numeric.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_numbers(a, b)
    try:
        return a - b
    except Exception as exc:
        raise RuntimeError(f"Failed to subtract values: {exc}") from exc


def multiply(a: Numeric, b: Numeric) -> Numeric:
    """Return the product a * b.

    Raises:
        TypeError: If either operand is not numeric.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_numbers(a, b)
    try:
        return a * b
    except Exception as exc:
        raise RuntimeError(f"Failed to multiply values: {exc}") from exc


def divide(a: Numeric, b: Numeric) -> float:
    """Return the quotient a / b.

    Args:
        a: Numerator.
        b: Denominator.

    Returns:
        The floating-point result of division.

    Raises:
        TypeError: If either operand is not numeric.
        ZeroDivisionError: If b is zero.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_numbers(a, b)
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    try:
        return a / b
    except Exception as exc:
        raise RuntimeError(f"Failed to divide values: {exc}") from exc


def modulo(a: Numeric, b: Numeric) -> Numeric:
    """Return the remainder of a % b.

    Args:
        a: Dividend.
        b: Divisor.

    Returns:
        The remainder.

    Raises:
        TypeError: If either operand is not numeric.
        ZeroDivisionError: If b is zero.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_numbers(a, b)
    if b == 0:
        raise ZeroDivisionError("Modulo by zero is not allowed.")
    try:
        return a % b
    except Exception as exc:
        raise RuntimeError(f"Failed to compute modulo: {exc}") from exc


__all__ = ["add", "subtract", "multiply", "divide", "modulo"]