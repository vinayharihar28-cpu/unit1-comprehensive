"""
Main module: menu-driven calculator for basic arithmetic, exponents, unit conversions,
and logarithms.

This module presents a simple text menu that calls functions from:
 - basic_arth.py
 - expo.py
 - conversions.py
 - logarithm.py

All functions validate input types and raise informative errors when inputs are invalid.
The menu handles input parsing and displays errors without crashing.
"""

from basic_arth import add, subtract, multiply, divide, modulo
from expo import square, cube, power, sqrt, cbrt, nth_root
from conversions import (
    c_to_f, c_to_k, c_to_r, c_to_re,
    f_to_c, f_to_k, f_to_r,
    k_to_c, k_to_f, k_to_r,
    r_to_k, r_to_c,
    re_to_c, re_to_f,
)
from logarithm import log10, log2, log_base


def _parse_numeric(value: str):
    """Parse input string to int if possible, otherwise float.
    Raises ValueError on invalid numeric input.
    """
    value = value.strip()
    if value.lower() in ("inf", "+inf", "-inf", "nan"):
        # reject special float strings for simplicity
        raise ValueError("Special float values are not accepted.")
    if any(c in value for c in ".eE"):
        return float(value)
    return int(value)


def _get_numeric_input(prompt: str):
    """Prompt the user until a valid numeric (int/float) is entered."""
    while True:
        try:
            raw = input(prompt)
            return _parse_numeric(raw)
        except ValueError as exc:
            print(f"Invalid number: {exc}. Try again.")


def _get_int_input(prompt: str):
    """Prompt until a valid integer (not boolean) is entered."""
    while True:
        try:
            val = _get_numeric_input(prompt)
            if not isinstance(val, int):
                raise ValueError("Expected integer value.")
            return val
        except ValueError as exc:
            print(f"Invalid integer: {exc}. Try again.")


def _pause():
    input("\nPress Enter to continue...")


def menu_basic_arithmetic():
    """Menu for arithmetic functions."""
    while True:
        print("\nBasic Arithmetic:")
        print("  1. Add (a + b)")
        print("  2. Subtract (a - b)")
        print("  3. Multiply (a * b)")
        print("  4. Divide (a / b)")
        print("  5. Modulo (a % b)")
        print("  0. Back to main menu")
        choice = input("Select an option: ").strip()
        if choice == "0":
            return
        if choice not in {"1", "2", "3", "4", "5"}:
            print("Invalid choice.")
            continue

        a = _get_numeric_input("Enter first number: ")
        b = _get_numeric_input("Enter second number: ")
        try:
            if choice == "1":
                print("Result:", add(a, b))
            elif choice == "2":
                print("Result:", subtract(a, b))
            elif choice == "3":
                print("Result:", multiply(a, b))
            elif choice == "4":
                print("Result:", divide(a, b))
            elif choice == "5":
                print("Result:", modulo(a, b))
        except Exception as exc:
            print("Error:", exc)
        _pause()


def menu_exponents():
    """Menu for exponent functions."""
    while True:
        print("\nExponents / Roots:")
        print("  1. Square (x^2)")
        print("  2. Cube (x^3)")
        print("  3. Power (x^y)")
        print("  4. Square root (sqrt(x))")
        print("  5. Cube root (cbrt(x))")
        print("  6. nth root")
        print("  0. Back to main menu")
        choice = input("Select an option: ").strip()
        if choice == "0":
            return
        if choice not in {"1", "2", "3", "4", "5", "6"}:
            print("Invalid choice.")
            continue

        x = _get_numeric_input("Enter x: ")
        try:
            if choice == "1":
                print("Result:", square(x))
            elif choice == "2":
                print("Result:", cube(x))
            elif choice == "3":
                y = _get_numeric_input("Enter y: ")
                print("Result:", power(x, y))
            elif choice == "4":
                print("Result:", sqrt(x))
            elif choice == "5":
                print("Result:", cbrt(x))
            elif choice == "6":
                n = _get_int_input("Enter n (positive integer): ")
                print("Result:", nth_root(x, n))
        except Exception as exc:
            print("Error:", exc)
        _pause()


def menu_conversions():
    """Menu for unit conversions (temperature)."""
    while True:
        print("\nConversions (Temperature):")
        print("  1. Celsius -> Fahrenheit")
        print("  2. Celsius -> Kelvin")
        print("  3. Celsius -> Rankine")
        print("  4. Celsius -> Réaumur")
        print("  5. Fahrenheit -> Celsius")
        print("  6. Fahrenheit -> Kelvin")
        print("  7. Fahrenheit -> Rankine")
        print("  8. Kelvin -> Celsius")
        print("  9. Kelvin -> Fahrenheit")
        print(" 10. Kelvin -> Rankine")
        print(" 11. Rankine -> Kelvin")
        print(" 12. Rankine -> Celsius")
        print(" 13. Réaumur -> Celsius")
        print(" 14. Réaumur -> Fahrenheit")
        print("  0. Back to main menu")
        choice = input("Select an option: ").strip()
        if choice == "0":
            return
        conv_map = {
            "1": (c_to_f, "Celsius -> Fahrenheit", "Celsius"),
            "2": (c_to_k, "Celsius -> Kelvin", "Celsius"),
            "3": (c_to_r, "Celsius -> Rankine", "Celsius"),
            "4": (c_to_re, "Celsius -> Réaumur", "Celsius"),
            "5": (f_to_c, "Fahrenheit -> Celsius", "Fahrenheit"),
            "6": (f_to_k, "Fahrenheit -> Kelvin", "Fahrenheit"),
            "7": (f_to_r, "Fahrenheit -> Rankine", "Fahrenheit"),
            "8": (k_to_c, "Kelvin -> Celsius", "Kelvin"),
            "9": (k_to_f, "Kelvin -> Fahrenheit", "Kelvin"),
            "10": (k_to_r, "Kelvin -> Rankine", "Kelvin"),
            "11": (r_to_k, "Rankine -> Kelvin", "Rankine"),
            "12": (r_to_c, "Rankine -> Celsius", "Rankine"),
            "13": (re_to_c, "Réaumur -> Celsius", "Réaumur"),
            "14": (re_to_f, "Réaumur -> Fahrenheit", "Réaumur"),
        }
        if choice not in conv_map:
            print("Invalid choice.")
            continue
        func, label, prompt_name = conv_map[choice]
        value = _get_numeric_input(f"Enter {prompt_name}: ")
        try:
            print(f"{label} result:", func(value))
        except Exception as exc:
            print("Error:", exc)
        _pause()


def menu_logarithms():
    """Menu for logarithm functions."""
    while True:
        print("\nLogarithms:")
        print("  1. log10(x)")
        print("  2. log2(x)")
        print("  3. log_base(x, base)")
        print("  0. Back to main menu")
        choice = input("Select an option: ").strip()
        if choice == "0":
            return
        if choice not in {"1", "2", "3"}:
            print("Invalid choice.")
            continue
        x = _get_numeric_input("Enter x (must be > 0): ")
        try:
            if choice == "1":
                print("Result:", log10(x))
            elif choice == "2":
                print("Result:", log2(x))
            elif choice == "3":
                base = _get_numeric_input("Enter base (positive and not 1): ")
                print("Result:", log_base(x, base))
        except Exception as exc:
            print("Error:", exc)
        _pause()


def main():
    """Main menu loop - choose calculator module to run."""
    while True:
        print("\nMenu - NewCalculator")
        print("  1. Basic arithmetic")
        print("  2. Exponents & roots")
        print("  3. Temperature conversions")
        print("  4. Logarithms")
        print("  0. Exit")
        choice = input("Select an option: ").strip()
        if choice == "0":
            print("Exiting.")
            return
        if choice == "1":
            menu_basic_arithmetic()
        elif choice == "2":
            menu_exponents()
        elif choice == "3":
            menu_conversions()
        elif choice == "4":
            menu_logarithms()
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()