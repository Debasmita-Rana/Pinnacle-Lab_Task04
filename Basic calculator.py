

def add(x, y):
    """Returns the sum of two numbers."""
    return x + y

def subtract(x, y):
    """Returns the difference of two numbers."""
    return x - y

def multiply(x, y):
    """Returns the product of two numbers."""
    return x * y

def divide(x, y):
    """Returns the quotient of two numbers. Handles division by zero."""
    if y == 0:

        return "Error: Cannot divide by zero!"
    return x / y

def calculator_cli():
    """
    Runs the main calculator interface loop.
    """
    print("=" * 30)
    print("  Basic Python Calculator")
    print("=" * 30)
    
    while True:
 
        print("\n--- Select Operation ---")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        print("0. Exit")

        choice = input("Enter choice (0-4): ")

        if choice == '0':
            print("\nCalculator exiting. Goodbye!")
            break

        if choice not in ('1', '2', '3', '4'):
            print("Invalid input. Please enter a number from 0 to 4.")
            continue

        try:
         
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter valid numerical values.")
            continue

        result = None
        
      
        if choice == '1':
            result = add(num1, num2)
            operation_symbol = "+"
        elif choice == '2':
            result = subtract(num1, num2)
            operation_symbol = "-"
        elif choice == '3':
            result = multiply(num1, num2)
            operation_symbol = "*"
        elif choice == '4':
            result = divide(num1, num2)
            operation_symbol = "/"

    
        if isinstance(result, str):
         
            print(f"\nResult: {result}")
        else:
            print(f"\nResult: {num1} {operation_symbol} {num2} = {result}")



if __name__ == "__main__":
    calculator_cli()
