a,b = map(int, input("Enter two numbers separated by space: ").split())
n = input("Enter the operation you want to perform (+, -, *, /): ")

if n == '+':
    result = a + b
elif n == '-':
    result = a - b
elif n == '*':
    result = a * b
elif n == '/':
    if b != 0:
        result = a / b
    else:
        result = "Error: Division by zero is not allowed."
else:
    result = "Error: Invalid operation."

print(f"The result of {a} {n} {b} is: {result}")