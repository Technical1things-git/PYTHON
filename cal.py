class Calculator:
    def add(self, a, b):
        return a + b

    def sub(self, a, b):
        return a - b

    def mul(self, a, b):
        return a * b

    def div(self, a, b):
        if b != 0:
            return a / b
        else:
            return "Error: Cannot divide by zero."


# Create object of Calculator class
calc = Calculator()

# Show menu
print(
    """
Select operation:
1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)
"""
)

# Take user choice
choice = int(input("Enter your choice (1/2/3/4): "))

if choice in (1, 2, 3, 4):
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == 1:
        print("Result:", calc.add(num1, num2))
    elif choice == 2:
        print("Result:", calc.sub(num1, num2))
    elif choice == 3:
        print("Result:", calc.mul(num1, num2))
    elif choice == 4:
        print("Result:", calc.div(num1, num2))
else:
    print("Invalid input.")
