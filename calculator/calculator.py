def add(num1, num2):
  """Returns the sum of two numbers."""
  return num1 + num2

def subtract(num1, num2):
  """Returns the difference of two numbers (num1 - num2)."""
  return num1 - num2

def multiply(num1, num2):
  """Returns the product of two numbers."""
  return num1 * num2

def divide(num1, num2):
  """Returns the quotient of two numbers (num1 / num2). Includes division by zero check."""
  if num2 == 0:
    return "Error: Cannot divide by zero"
  return num1 / num2

def main():
  """
  Main function to handle user input and perform calculations.
  """
  print("--- Simple Calculator ---")

  # Get first number input
  while True:
    try:
      # Use float() to allow for both integers and decimals
      number1 = float(input("Enter the first number: "))
      break
    except ValueError:
      print("Invalid input. Please enter a valid number.")

  # Get second number input
  while True:
    try:
      number2 = float(input("Enter the second number: "))
      break
    except ValueError:
      print("Invalid input. Please enter a valid number.")

  print(f"\nNumbers entered: {number1} and {number2}\n")

  # Perform and display all operations
  print(f"Addition ({number1} + {number2}): {add(number1, number2)}")
  print(f"Subtraction ({number1} - {number2}): {subtract(number1, number2)}")
  print(f"Multiplication ({number1} * {number2}): {multiply(number1, number2)}")

  # Division result includes error handling
  division_result = divide(number1, number2)
  print(f"Division ({number1} / {number2}): {division_result}")

if __name__ == "__main__":
  main()
