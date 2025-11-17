# Contributing to NewCalculator

Thank you for your interest in contributing to NewCalculator! This document provides guidelines and instructions for contributing to the project.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Making Changes](#making-changes)
- [Coding Standards](#coding-standards)
- [Commit Messages](#commit-messages)
- [Submitting Changes](#submitting-changes)
- [Testing](#testing)
- [Documentation](#documentation)
- [Reporting Bugs](#reporting-bugs)
- [Suggesting Features](#suggesting-features)

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inspiring community for all. Please read and adhere to our Code of Conduct:

- **Be Respectful**: Treat all contributors with respect and dignity
- **Be Inclusive**: Welcome contributions from developers of all skill levels
- **Be Constructive**: Provide helpful feedback and criticism
- **Be Professional**: Keep discussions focused and productive

## Getting Started

### Prerequisites

- Python 3.7 or higher
- Git version control system
- A GitHub account
- Basic knowledge of Python programming

### Fork and Clone

1. **Fork the repository** on GitHub
   - Click the "Fork" button on the repository page
   - This creates a copy under your GitHub account

2. **Clone your fork locally**
   ```bash
   git clone https://github.com/YOUR-USERNAME/newCalculator.git
   cd newCalculator
   ```

3. **Add upstream remote**
   ```bash
   git remote add upstream https://github.com/ORIGINAL-REPO/newCalculator.git
   ```

## Development Setup

### Create a Virtual Environment (Optional but Recommended)

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Verify Installation

```bash
# Test that Python is working
python --version

# Test the calculator
python main.py
```

## Making Changes

### Create a Feature Branch

```bash
# Update your local repository
git fetch upstream
git checkout main
git merge upstream/main

# Create a new branch for your feature
git checkout -b feature/your-feature-name
```

### Branch Naming Convention

Use descriptive branch names:
- `feature/add-exponent-function` - for new features
- `bugfix/fix-division-error` - for bug fixes
- `docs/update-readme` - for documentation updates
- `refactor/improve-error-handling` - for refactoring

### Make Your Changes

1. Modify files as needed
2. Test your changes thoroughly
3. Ensure no syntax errors exist
4. Keep changes focused and minimal

## Coding Standards

### Python Style Guide

Follow PEP 8 conventions:

```python
# Good: Clear, readable code with proper spacing
def add(a: Numeric, b: Numeric) -> Numeric:
    """Return the sum of a and b."""
    _validate_numbers(a, b)
    try:
        return a + b
    except Exception as exc:
        raise RuntimeError(f"Failed to add values: {exc}") from exc

# Avoid: Unclear variable names, poor formatting
def a(x,y):
    if not isinstance(x,int):raise TypeError()
    return x+y
```

### Type Hints

Always include type hints for function parameters and return values:

```python
# Good
def calculate_power(base: Numeric, exponent: Numeric) -> Numeric:
    """Calculate base raised to exponent."""
    ...

# Avoid
def calculate_power(base, exponent):
    """Calculate base raised to exponent."""
    ...
```

### Docstrings

Write comprehensive docstrings following Google style:

```python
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

    Example:
        >>> divide(10, 2)
        5.0
        >>> divide(15, 3)
        5.0
    """
    _validate_numbers(a, b)
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    try:
        return a / b
    except Exception as exc:
        raise RuntimeError(f"Failed to divide values: {exc}") from exc
```

### Error Handling

Implement comprehensive error handling:

```python
# Good: Specific exceptions with informative messages
try:
    result = math.sqrt(x)
except ValueError:
    raise ValueError("Input must be non-negative for square root.")
except Exception as exc:
    raise RuntimeError(f"Failed to compute sqrt: {exc}") from exc

# Avoid: Bare except clauses
try:
    result = math.sqrt(x)
except:
    print("Error")
```

### Naming Conventions

```python
# Constants: UPPER_CASE
ABSOLUTE_ZERO_CELSIUS = -273.15

# Functions and variables: lower_case_with_underscores
def calculate_temperature_conversion():
    celsius_value = 25
    fahrenheit_result = celsius_value * 9/5 + 32
    return fahrenheit_result

# Classes: PascalCase (if applicable)
class TemperatureConverter:
    """Convert between temperature scales."""
    pass

# Private functions: _leading_underscore
def _validate_numeric(value: object, name: str = "value") -> None:
    """Validate numeric input (internal use)."""
    pass
```

## Commit Messages

### Commit Message Format

Write clear, descriptive commit messages:

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

- `feat`: A new feature
- `fix`: A bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, missing semicolons, etc.)
- `refactor`: Code refactoring without feature changes
- `perf`: Performance improvements
- `test`: Adding or updating tests
- `chore`: Build process, dependencies, tools

### Examples

```bash
# Good commit messages
git commit -m "feat(expo): add nth_root function with validation"
git commit -m "fix(conversions): correct Rankine to Celsius formula"
git commit -m "docs(readme): add temperature conversion examples"
git commit -m "refactor(basic_arth): improve error handling in divide"
git commit -m "style: fix PEP 8 violations in main.py"

# Avoid
git commit -m "fixed stuff"
git commit -m "WIP"
git commit -m "asdf"
```

### Detailed Commit Message

For complex changes, provide a detailed message:

```
feat(logarithm): add custom base logarithm support

- Implement log_base() function for arbitrary base calculations
- Add validation for base > 0 and base ≠ 1
- Include comprehensive error handling
- Update docstrings with examples

Fixes #42
```

## Submitting Changes

### Push Your Changes

```bash
# Ensure your branch is up to date
git fetch upstream
git rebase upstream/main

# Push your branch
git push origin feature/your-feature-name
```

### Create a Pull Request (PR)

1. **Go to GitHub** and navigate to your fork
2. **Click "New Pull Request"**
3. **Select your branch** for comparison
4. **Write a descriptive title** (follow commit message format)
5. **Fill in the PR description:**

```markdown
## Description
Brief explanation of changes made.

## Type of Change
- [ ] Bug fix (non-breaking)
- [ ] New feature (non-breaking)
- [ ] Breaking change
- [ ] Documentation update

## Related Issue
Fixes #<issue_number>

## Testing
Describe testing performed:
- [ ] Tested locally
- [ ] All edge cases covered
- [ ] Error handling verified

## Checklist
- [ ] Code follows PEP 8 style
- [ ] Docstrings updated
- [ ] Type hints included
- [ ] Error handling implemented
- [ ] Changes tested
- [ ] No new warnings
```

### PR Review Process

- Maintainers will review your PR
- Respond to feedback constructively
- Make requested changes in new commits
- Avoid force-pushing after review starts

## Testing

### Running Tests

```bash
# Test individual modules
python -c "from basic_arth import add; print(add(5, 3))"
python -c "from expo import square; print(square(7))"
python -c "from conversions import c_to_f; print(c_to_f(0))"
python -c "from logarithm import log10; print(log10(100))"
```

### Test Cases to Consider

```python
# Test normal cases
assert add(5, 3) == 8
assert subtract(10, 4) == 6
assert multiply(6, 7) == 42
assert divide(20, 4) == 5.0
assert modulo(17, 5) == 2

# Test edge cases
assert add(0, 0) == 0
assert multiply(5, 0) == 0
assert power(2, 0) == 1

# Test error handling
try:
    divide(10, 0)
    assert False, "Should raise ZeroDivisionError"
except ZeroDivisionError:
    pass

try:
    sqrt(-5)
    assert False, "Should raise ValueError"
except ValueError:
    pass

# Test type validation
try:
    add("5", 3)
    assert False, "Should raise TypeError"
except TypeError:
    pass
```

### Creating Test Files (Optional)

For substantial contributions, consider creating test files:

```python
# filepath: test_basic_arth.py
import pytest
from basic_arth import add, divide

def test_add_positive_numbers():
    assert add(5, 3) == 8

def test_add_negative_numbers():
    assert add(-5, -3) == -8

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
```

## Documentation

### Update Documentation

- **README.md**: Update if adding new features or changing usage
- **Function docstrings**: Always include for new functions
- **Comments**: Add inline comments for complex logic
- **CHANGELOG**: Document major changes

### Documentation Format

```markdown
## New Feature Title

Brief description of what the feature does.

### Usage Example

```python
from module import function

result = function(param)
print(result)
```

### Parameters

- `param1`: Description of parameter
- `param2`: Description of parameter

### Returns

Description of return value.

### Raises

- `ExceptionType`: When this exception occurs
```

## Reporting Bugs

### Before Submitting a Bug Report

- Check existing issues to avoid duplicates
- Try to reproduce the issue
- Collect relevant information

### Bug Report Format

```markdown
## Description
Brief description of the bug.

## Steps to Reproduce
1. Step one
2. Step two
3. ...

## Expected Behavior
What should happen.

## Actual Behavior
What actually happened.

## Environment
- Python version: 3.x.x
- Operating System: Windows/macOS/Linux
- Other relevant info

## Error Message
```
Paste the full error traceback here
```

## Possible Solution (Optional)
If you have ideas for fixing the bug.
```

## Suggesting Features

### Feature Request Format

```markdown
## Description
Clear description of the feature.

## Motivation
Why is this feature needed?

## Proposed Solution
How should it work?

## Example Usage
```python
# How would users interact with this feature?
```

## Alternatives Considered
Other approaches you've thought about.

## Additional Context
Any other relevant information.
```

## Development Tips

### Useful Commands

```bash
# Check Python syntax
python -m py_compile main.py

# View file structure
tree /F  # Windows
tree -L 2  # macOS/Linux

# Run the calculator
python main.py

# Test imports
python -c "import basic_arth, expo, conversions, logarithm"
```

### Debugging

```python
# Add debug prints
print(f"Debug: variable = {variable}")

# Use Python debugger
import pdb
pdb.set_trace()  # Execution stops here

# Check types
print(type(variable))
print(isinstance(variable, numbers.Real))
```

## Getting Help

- **Issues**: Open an issue for bugs or features
- **Discussions**: Use discussions for questions
- **Contacts**: Reach out to maintainers if needed

## Recognition

Contributors will be recognized in:
- Pull request comments
- Project README
- Release notes

## License

By contributing, you agree that your contributions will be licensed under the same license as the project (MIT License).

---

**Thank you for contributing to NewCalculator!**

We appreciate your efforts to improve this project. Happy coding! 🚀

**Last Updated:** November 17, 2025