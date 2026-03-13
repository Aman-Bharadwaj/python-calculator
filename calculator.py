def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

num1 = float(input("Enter first number: "))
op = input("Enter operation (+ - * /): ")
num2 = float(input("Enter second number: "))


if op == "+":
    print("result:", add(num1, num2))

elif op == "-":
    print("result: ", subtract(num1, num2))    

elif op == "*":
    print("result:", multiply(num1, num2))

elif op == "/":
    print("result:", divide(num1, num2))

else:
    print("invalid operation")      