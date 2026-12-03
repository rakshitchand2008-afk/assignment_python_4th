import math

number = float(input("Enter a number for square root: "))
factorial_number = int(input("Enter a non-negative integer for factorial: "))
if number >= 0:
    print("Square root:", math.sqrt(number))
else:
    print("Square root is not defined for negative numbers")
if factorial_number >= 0:
    print("Factorial:", math.factorial(factorial_number))
else:
    print("Factorial is not defined for negative numbers")
