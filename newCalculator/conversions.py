import numbers
from typing import Union

Numeric = Union[int, float]


def _validate_numeric(value: object, name: str = "value") -> None:
    """Ensure value is a real numeric (int/float) and not bool."""
    if not (isinstance(value, numbers.Real) and not isinstance(value, bool)):
        raise TypeError(f"{name} must be a numeric real type (int/float).")


def _validate_kelvin_like(value: Numeric, name: str = "value") -> None:
    """Ensure a Kelvin-like input (Kelvin or Rankine) is non-negative."""
    _validate_numeric(value, name)
    if value < 0:
        raise ValueError(f"{name} must be non-negative for absolute temperature scales.")


def c_to_f(celsius: Numeric) -> float:
    """Convert Celsius to Fahrenheit.

    Formula: F = C * 9/5 + 32

    Raises:
        TypeError: If the input is not numeric.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_numeric(celsius, "celsius")
    try:
        return celsius * 9.0 / 5.0 + 32.0
    except Exception as exc:
        raise RuntimeError(f"Failed to convert Celsius to Fahrenheit: {exc}") from exc


def c_to_k(celsius: Numeric) -> float:
    """Convert Celsius to Kelvin.

    Formula: K = C + 273.15

    Raises:
        TypeError: If the input is not numeric.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_numeric(celsius, "celsius")
    try:
        return celsius + 273.15
    except Exception as exc:
        raise RuntimeError(f"Failed to convert Celsius to Kelvin: {exc}") from exc


def c_to_r(celsius: Numeric) -> float:
    """Convert Celsius to Rankine.

    Formula: R = (C + 273.15) * 9/5

    Raises:
        TypeError: If the input is not numeric.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_numeric(celsius, "celsius")
    try:
        return (celsius + 273.15) * 9.0 / 5.0
    except Exception as exc:
        raise RuntimeError(f"Failed to convert Celsius to Rankine: {exc}") from exc


def c_to_re(celsius: Numeric) -> float:
    """Convert Celsius to Réaumur.

    Formula: Re = C * 4/5

    Raises:
        TypeError: If the input is not numeric.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_numeric(celsius, "celsius")
    try:
        return celsius * 4.0 / 5.0
    except Exception as exc:
        raise RuntimeError(f"Failed to convert Celsius to Réaumur: {exc}") from exc


def f_to_c(fahrenheit: Numeric) -> float:
    """Convert Fahrenheit to Celsius.

    Formula: C = (F - 32) * 5/9

    Raises:
        TypeError: If the input is not numeric.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_numeric(fahrenheit, "fahrenheit")
    try:
        return (fahrenheit - 32.0) * 5.0 / 9.0
    except Exception as exc:
        raise RuntimeError(f"Failed to convert Fahrenheit to Celsius: {exc}") from exc


def f_to_k(fahrenheit: Numeric) -> float:
    """Convert Fahrenheit to Kelvin.

    Formula: K = (F - 32) * 5/9 + 273.15

    Raises:
        TypeError: If the input is not numeric.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_numeric(fahrenheit, "fahrenheit")
    try:
        return (fahrenheit - 32.0) * 5.0 / 9.0 + 273.15
    except Exception as exc:
        raise RuntimeError(f"Failed to convert Fahrenheit to Kelvin: {exc}") from exc


def f_to_r(fahrenheit: Numeric) -> float:
    """Convert Fahrenheit to Rankine.

    Formula: R = F + 459.67

    Raises:
        TypeError: If the input is not numeric.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_numeric(fahrenheit, "fahrenheit")
    try:
        return fahrenheit + 459.67
    except Exception as exc:
        raise RuntimeError(f"Failed to convert Fahrenheit to Rankine: {exc}") from exc


def k_to_c(kelvin: Numeric) -> float:
    """Convert Kelvin to Celsius.

    Formula: C = K - 273.15

    Raises:
        TypeError: If the input is not numeric.
        ValueError: If Kelvin < 0.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_kelvin_like(kelvin, "kelvin")
    try:
        return kelvin - 273.15
    except Exception as exc:
        raise RuntimeError(f"Failed to convert Kelvin to Celsius: {exc}") from exc


def k_to_f(kelvin: Numeric) -> float:
    """Convert Kelvin to Fahrenheit.

    Formula: F = (K - 273.15) * 9/5 + 32

    Raises:
        TypeError: If the input is not numeric.
        ValueError: If Kelvin < 0.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_kelvin_like(kelvin, "kelvin")
    try:
        return (kelvin - 273.15) * 9.0 / 5.0 + 32.0
    except Exception as exc:
        raise RuntimeError(f"Failed to convert Kelvin to Fahrenheit: {exc}") from exc


def k_to_r(kelvin: Numeric) -> float:
    """Convert Kelvin to Rankine.

    Formula: R = K * 9/5

    Raises:
        TypeError: If the input is not numeric.
        ValueError: If Kelvin < 0.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_kelvin_like(kelvin, "kelvin")
    try:
        return kelvin * 9.0 / 5.0
    except Exception as exc:
        raise RuntimeError(f"Failed to convert Kelvin to Rankine: {exc}") from exc


def r_to_k(rankine: Numeric) -> float:
    """Convert Rankine to Kelvin.

    Formula: K = R * 5/9

    Raises:
        TypeError: If the input is not numeric.
        ValueError: If Rankine < 0.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_kelvin_like(rankine, "rankine")
    try:
        return rankine * 5.0 / 9.0
    except Exception as exc:
        raise RuntimeError(f"Failed to convert Rankine to Kelvin: {exc}") from exc


def r_to_c(rankine: Numeric) -> float:
    """Convert Rankine to Celsius.

    Formula: C = (R - 491.67) * 5/9  (equivalent to K - 273.15 where K = R * 5/9)

    Raises:
        TypeError: If the input is not numeric.
        ValueError: If Rankine < 0.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_kelvin_like(rankine, "rankine")
    try:
        return (rankine - 491.67) * 5.0 / 9.0
    except Exception as exc:
        raise RuntimeError(f"Failed to convert Rankine to Celsius: {exc}") from exc


def re_to_c(reaumur: Numeric) -> float:
    """Convert Réaumur to Celsius.

    Formula: C = Re * 5/4

    Raises:
        TypeError: If the input is not numeric.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_numeric(reaumur, "reaumur")
    try:
        return reaumur * 5.0 / 4.0
    except Exception as exc:
        raise RuntimeError(f"Failed to convert Réaumur to Celsius: {exc}") from exc


def re_to_f(reaumur: Numeric) -> float:
    """Convert Réaumur to Fahrenheit.

    Formula: F = Re * 9/4 + 32

    Raises:
        TypeError: If the input is not numeric.
        RuntimeError: For unexpected arithmetic errors.
    """
    _validate_numeric(reaumur, "reaumur")
    try:
        return reaumur * 9.0 / 4.0 + 32.0
    except Exception as exc:
        raise RuntimeError(f"Failed to convert Réaumur to Fahrenheit: {exc}") from exc


__all__ = [
    "c_to_f",
    "c_to_k",
    "c_to_r",
    "c_to_re",
    "f_to_c",
    "f_to_k",
    "f_to_r",
    "k_to_c",
    "k_to_f",
    "k_to_r",
    "r_to_k",
    "r_to_c",
    "re_to_c",
    "re_to_f",
]