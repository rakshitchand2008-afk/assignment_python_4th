import math

number = float(input("Enter a number: "))
if number < 0:
    print("Square root is not defined for negative numbers")
else:
    print("Square root:", math.sqrt(number))
