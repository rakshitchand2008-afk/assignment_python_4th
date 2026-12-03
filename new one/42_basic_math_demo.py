import basic_math

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
print("Addition:", basic_math.add(a, b))
print("Subtraction:", basic_math.subtract(a, b))
print("Multiplication:", basic_math.multiply(a, b))
try:
    print("Division:", basic_math.divide(a, b))
except ValueError as error:
    print(error)
