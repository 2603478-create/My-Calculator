
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition:", add(num1, num2))
print("Subtraction:", subtract(num1, num2))
def multiply(a, b):
    return a * b
def divide(a, b):
    if b != 0:
        return a / b
    return "Cannot divide by zero"
print("Thank you for using My Calculator!")