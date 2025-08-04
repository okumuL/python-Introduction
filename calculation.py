# calculation.py
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero."
    return x / y

# # Get user input
# x = float(input("Enter the first number: "))
# y = float(input("Enter the second number: "))
# operation = input("Choose operation (+, -, *, /): ")

# if operation == '+':
#     result = add(x, y)
# elif operation == '-':
#     result = subtract(x, y)
# elif operation == '*':
#     result = multiply(x, y)
# elif operation == '/':
#     result = divide(x, y)
#     result = "Invalid operation."

# print("Result:", result)
# ...existing code...

x = float(input("Enter the first number: "))
y = float(input("Enter the second number: "))

print("Addition:", add(x, y))
print("Subtraction:", subtract(x, y))
print("Multiplication:", multiply(x, y))
print("Division:", divide(x, y))
# ...existing code...