class Calculator:
    def calculate(self, a, b, operation):
        if operation == "+":
            return a + b
        elif operation == "-":
            return a - b
        elif operation == "*":
            return a * b
        elif operation == "/":
            return a / b if b != 0 else "Error: Division by zero"
        else:
            return "Invalid operation"
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /): ").lower()
calc = Calculator()
result = calc.calculate(a, b, operation)
print("Result:", result)
