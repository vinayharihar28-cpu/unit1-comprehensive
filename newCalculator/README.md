# NewCalculator

A comprehensive, menu-driven calculator application written in Python. Supports basic arithmetic operations, exponents, roots, temperature unit conversions, and logarithmic calculations with robust error handling and input validation.

## Features

### 1. **Basic Arithmetic**
Perform fundamental mathematical operations with two numeric operands:
- **Add**: a + b
- **Subtract**: a - b
- **Multiply**: a × b
- **Divide**: a ÷ b (with zero-division protection)
- **Modulo**: a % b (remainder operation)

### 2. **Exponents & Roots**
Calculate powers and roots with comprehensive support:
- **Square**: x²
- **Cube**: x³
- **Power**: x^y (any base and exponent)
- **Square Root**: √x (non-negative values)
- **Cube Root**: ∛x (supports negative values)
- **nth Root**: x^(1/n) (with validation for real results)

### 3. **Temperature Conversions**
Convert between multiple temperature scales:
- **Celsius** ↔ Fahrenheit, Kelvin, Rankine, Réaumur
- **Fahrenheit** ↔ Celsius, Kelvin, Rankine
- **Kelvin** ↔ Celsius, Fahrenheit, Rankine
- **Rankine** ↔ Kelvin, Celsius
- **Réaumur** ↔ Celsius, Fahrenheit

### 4. **Logarithms**
Calculate logarithmic values:
- **log₁₀(x)**: Base 10 logarithm
- **log₂(x)**: Base 2 logarithm
- **logₙ(x)**: Custom base logarithm

## Project Structure

```
newCalculator/
├── basic_arth.py          # Arithmetic functions (+, -, ×, ÷, %)
├── expo.py                # Exponent and root functions (², ³, ^y, √, ∛, ⁿ√)
├── conversions.py         # Temperature conversion functions
├── logarithm.py           # Logarithmic functions (log₁₀, log₂, logₙ)
├── main.py                # Menu-driven interface
├── README.md              # Project documentation
└── __pycache__/           # Python cache directory
```

## Installation

### Prerequisites
- Python 3.7 or higher
- No external dependencies required (uses only Python standard library)

### Setup
1. Clone the repository:
```bash
git clone https://github.com/yourusername/newCalculator.git
cd newCalculator
```

2. Verify all files are present:
```bash
ls -la
```

## Usage

### Running the Calculator

Execute the main module:
```bash
python main.py
```

### Menu Navigation

The calculator presents a hierarchical menu system:

```
Menu - NewCalculator
  1. Basic arithmetic
  2. Exponents & roots
  3. Temperature conversions
  4. Logarithms
  0. Exit
```

Select an option by entering the corresponding number, then follow the prompts.

## Examples

### Example 1: Basic Arithmetic Operations

#### Add Two Numbers
```
$ python main.py

Menu - NewCalculator
  1. Basic arithmetic
  2. Exponents & roots
  3. Temperature conversions
  4. Logarithms
  0. Exit
Select an option: 1

Basic Arithmetic:
  1. Add (a + b)
  2. Subtract (a - b)
  3. Multiply (a * b)
  4. Divide (a / b)
  5. Modulo (a % b)
  0. Back to main menu
Select an option: 1
Enter first number: 25
Enter second number: 15
Result: 40

Press Enter to continue...
```

#### Divide Two Numbers
```
Select an option: 1
Select an option: 4
Enter first number: 100
Enter second number: 4
Result: 25.0

Press Enter to continue...
```

#### Modulo Operation
```
Select an option: 1
Select an option: 5
Enter first number: 17
Enter second number: 5
Result: 2

Press Enter to continue...
```

### Example 2: Exponent and Root Operations

#### Calculate Square
```
Select an option: 2

Exponents / Roots:
  1. Square (x^2)
  2. Cube (x^3)
  3. Power (x^y)
  4. Square root (sqrt(x))
  5. Cube root (cbrt(x))
  6. nth root
  0. Back to main menu
Select an option: 1
Enter x: 12
Result: 144

Press Enter to continue...
```

#### Calculate Power
```
Select an option: 2
Select an option: 3
Enter x: 2
Enter y: 10
Result: 1024

Press Enter to continue...
```

#### Calculate Square Root
```
Select an option: 2
Select an option: 4
Enter x: 144
Result: 12.0

Press Enter to continue...
```

#### Calculate Cube Root
```
Select an option: 2
Select an option: 5
Enter x: 27
Result: 3.0

Press Enter to continue...
```

#### Calculate nth Root
```
Select an option: 2
Select an option: 6
Enter x: 256
Enter n (positive integer): 4
Result: 4.0

Press Enter to continue...
```

### Example 3: Temperature Conversions

#### Celsius to Fahrenheit
```
Select an option: 3

Conversions (Temperature):
  1. Celsius -> Fahrenheit
  2. Celsius -> Kelvin
  3. Celsius -> Rankine
  4. Celsius -> Réaumur
  5. Fahrenheit -> Celsius
  6. Fahrenheit -> Kelvin
  7. Fahrenheit -> Rankine
  8. Kelvin -> Celsius
  9. Kelvin -> Fahrenheit
 10. Kelvin -> Rankine
 11. Rankine -> Kelvin
 12. Rankine -> Celsius
 13. Réaumur -> Celsius
 14. Réaumur -> Fahrenheit
  0. Back to main menu
Select an option: 1
Enter Celsius: 25
Celsius -> Fahrenheit result: 77.0

Press Enter to continue...
```

#### Celsius to Kelvin
```
Select an option: 3
Select an option: 2
Enter Celsius: 0
Celsius -> Kelvin result: 273.15

Press Enter to continue...
```

#### Fahrenheit to Celsius
```
Select an option: 3
Select an option: 5
Enter Fahrenheit: 32
Fahrenheit -> Celsius result: 0.0

Press Enter to continue...
```

#### Kelvin to Celsius
```
Select an option: 3
Select an option: 8
Enter Kelvin: 373.15
Kelvin -> Celsius result: 100.0

Press Enter to continue...
```

#### Celsius to Rankine
```
Select an option: 3
Select an option: 3
Enter Celsius: 100
Celsius -> Rankine result: 671.67

Press Enter to continue...
```

### Example 4: Logarithmic Operations

#### Base 10 Logarithm
```
Select an option: 4

Logarithms:
  1. log10(x)
  2. log2(x)
  3. log_base(x, base)
  0. Back to main menu
Select an option: 1
Enter x (must be > 0): 1000
Result: 3.0

Press Enter to continue...
```

#### Base 2 Logarithm
```
Select an option: 4
Select an option: 2
Enter x (must be > 0): 256
Result: 8.0

Press Enter to continue...
```

#### Custom Base Logarithm
```
Select an option: 4
Select an option: 3
Enter x (must be > 0): 8
Enter base (positive and not 1): 2
Result: 3.0

Press Enter to continue...
```

### Example 5: Error Handling

#### Invalid Input Type
```
Select an option: 1
Select an option: 1
Enter first number: abc
Invalid number: invalid literal for int() with base 10: 'abc'. Try again.
Enter first number: 10
Enter second number: hello
Invalid number: invalid literal for int() with base 10: 'hello'. Try again.
Enter second number: 5
Result: 15
```

#### Division by Zero
```
Select an option: 1
Select an option: 4
Enter first number: 100
Enter second number: 0
Error: Division by zero is not allowed.

Press Enter to continue...
```

#### Modulo by Zero
```
Select an option: 1
Select an option: 5
Enter first number: 20
Enter second number: 0
Error: Modulo by zero is not allowed.

Press Enter to continue...
```

#### Negative Square Root
```
Select an option: 2
Select an option: 4
Enter x: -16
Error: sqrt requires a non-negative value.

Press Enter to continue...
```

#### Invalid Logarithm Base
```
Select an option: 4
Select an option: 3
Enter x (must be > 0): 8
Enter base (positive and not 1): 1
Error: base cannot be 1.

Press Enter to continue...
```

#### Negative Logarithm Input
```
Select an option: 4
Select an option: 1
Enter x (must be > 0): -5
Error: x must be greater than 0 for logarithms.

Press Enter to continue...
```

## Programmatic Usage

You can also import and use individual modules directly in your Python code:

### Using Basic Arithmetic
```python
from basic_arth import add, subtract, multiply, divide, modulo

# Simple calculations
print(add(10, 5))           # Output: 15
print(subtract(20, 8))      # Output: 12
print(multiply(6, 7))       # Output: 42
print(divide(100, 4))       # Output: 25.0
print(modulo(17, 5))        # Output: 2

# Error handling
try:
    result = divide(10, 0)
except ZeroDivisionError as e:
    print(f"Error: {e}")     # Error: Division by zero is not allowed.
```

### Using Exponents and Roots
```python
from expo import square, cube, power, sqrt, cbrt, nth_root

# Exponent calculations
print(square(5))            # Output: 25
print(cube(3))              # Output: 27
print(power(2, 8))          # Output: 256
print(power(10, 3))         # Output: 1000

# Root calculations
print(sqrt(144))            # Output: 12.0
print(cbrt(27))             # Output: 3.0
print(nth_root(16, 4))      # Output: 2.0
print(nth_root(32, 5))      # Output: 2.0

# Handling negative cube roots
print(cbrt(-8))             # Output: -2.0

# Error handling
try:
    result = sqrt(-9)
except ValueError as e:
    print(f"Error: {e}")     # Error: sqrt requires a non-negative value.
```

### Using Temperature Conversions
```python
from conversions import c_to_f, c_to_k, f_to_c, k_to_c

# Celsius conversions
print(c_to_f(0))            # Output: 32.0
print(c_to_f(100))          # Output: 212.0
print(c_to_f(25))           # Output: 77.0
print(c_to_k(0))            # Output: 273.15

# Fahrenheit conversions
print(f_to_c(32))           # Output: 0.0
print(f_to_c(212))          # Output: 100.0

# Kelvin conversions
print(k_to_c(273.15))       # Output: 0.0
print(k_to_c(373.15))       # Output: 100.0

# Conversion chain example
celsius = 25
fahrenheit = c_to_f(celsius)
print(f"{celsius}°C = {fahrenheit}°F")  # 25°C = 77.0°F

kelvin = c_to_k(celsius)
print(f"{celsius}°C = {kelvin}K")       # 25°C = 298.15K
```

### Using Logarithms
```python
from logarithm import log10, log2, log_base

# Base 10 logarithms
print(log10(1))             # Output: 0.0
print(log10(10))            # Output: 1.0
print(log10(100))           # Output: 2.0
print(log10(1000))          # Output: 3.0

# Base 2 logarithms
print(log2(2))              # Output: 1.0
print(log2(8))              # Output: 3.0
print(log2(256))            # Output: 8.0

# Custom base logarithms
print(log_base(8, 2))       # Output: 3.0
print(log_base(27, 3))      # Output: 3.0
print(log_base(1000, 10))   # Output: 3.0

# Error handling
try:
    result = log_base(8, 1)
except ValueError as e:
    print(f"Error: {e}")     # Error: base cannot be 1.
```

## Module Documentation

### basic_arth.py
Arithmetic operations with comprehensive error handling.

**Functions:**
- `add(a: Numeric, b: Numeric) -> Numeric`
- `subtract(a: Numeric, b: Numeric) -> Numeric`
- `multiply(a: Numeric, b: Numeric) -> Numeric`
- `divide(a: Numeric, b: Numeric) -> float`
- `modulo(a: Numeric, b: Numeric) -> Numeric`

**Exceptions:**
- `TypeError`: Non-numeric operands
- `ZeroDivisionError`: Division/modulo by zero
- `RuntimeError`: Unexpected arithmetic errors

### expo.py
Exponent and root calculations with validation.

**Functions:**
- `square(x: Numeric) -> Numeric`
- `cube(x: Numeric) -> Numeric`
- `power(x: Numeric, y: Numeric) -> Numeric`
- `sqrt(x: Numeric) -> float`
- `cbrt(x: Numeric) -> float`
- `nth_root(x: Numeric, n: int) -> float`

**Exceptions:**
- `TypeError`: Invalid parameter types
- `ValueError`: Invalid values (e.g., negative sqrt, invalid root order)
- `RuntimeError`: Arithmetic errors or overflow

### conversions.py
Temperature unit conversions between 5 scales.

**Supported Conversions:**
- Celsius (C), Fahrenheit (F), Kelvin (K), Rankine (R), Réaumur (Re)

**Functions:** 14 conversion functions covering all scale pairs
- `c_to_f()`, `c_to_k()`, `c_to_r()`, `c_to_re()`
- `f_to_c()`, `f_to_k()`, `f_to_r()`
- `k_to_c()`, `k_to_f()`, `k_to_r()`
- `r_to_k()`, `r_to_c()`
- `re_to_c()`, `re_to_f()`

**Exceptions:**
- `TypeError`: Non-numeric input
- `ValueError`: Negative absolute temperature values
- `RuntimeError`: Arithmetic errors

### logarithm.py
Logarithmic calculations with positive value validation.

**Functions:**
- `log10(x: Numeric) -> float`: Base 10 logarithm
- `log2(x: Numeric) -> float`: Base 2 logarithm
- `log_base(x: Numeric, base: Numeric) -> float`: Custom base logarithm

**Exceptions:**
- `TypeError`: Non-numeric input or invalid base type
- `ValueError`: Non-positive values or invalid base (≤0 or =1)
- `RuntimeError`: Arithmetic errors

### main.py
User interface with menu-driven navigation and input handling.

**Key Features:**
- Input validation and parsing
- Error handling with user-friendly messages
- Hierarchical menu system
- Graceful error recovery

## Error Handling

All modules implement comprehensive error handling:

### Type Validation
- Only numeric types (int/float) are accepted
- Boolean values are explicitly rejected
- Clear error messages identify invalid inputs

### Value Validation
- Zero-division protection in arithmetic and modulo
- Negative value handling in logarithms and roots
- Absolute temperature validation (Kelvin, Rankine must be ≥ 0)
- Logarithm base constraints (positive, ≠ 1)

### Runtime Protection
- Try-catch blocks around all calculations
- Informative error messages with context
- Menu system recovery on errors

## Testing

To test individual functions:

```python
# Test arithmetic
from basic_arth import add, divide
print(add(5, 3))        # 8
print(divide(10, 2))    # 5.0

# Test exponents
from expo import square, power
print(square(5))        # 25
print(power(2, 10))     # 1024

# Test conversions
from conversions import c_to_f
print(c_to_f(100))      # 212.0

# Test logarithms
from logarithm import log10
print(log10(1000))      # 3.0
```

## Version History

### v1.0.0 (Initial Release)
- Basic arithmetic operations
- Exponent and root calculations
- Temperature conversions (5 scales)
- Logarithmic functions
- Menu-driven interface
- Comprehensive error handling

## Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Code Style

- Follow PEP 8 conventions
- Include docstrings for all functions
- Add type hints for function parameters and returns
- Implement comprehensive error handling
- Test edge cases and error conditions

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

Created as a BCA Semester 3 VCS Project

## Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing documentation
- Review function docstrings for detailed parameter requirements

## Acknowledgments

- Python Standard Library (`math`, `numbers` modules)
- Best practices in scientific computing
- Temperature scale conversion formulas

---

**Last Updated:** November 17, 2025