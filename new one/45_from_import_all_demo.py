from math import *

number = float(input("Enter a number for square root: "))
factorial_number = int(input("Enter a non-negative integer for factorial: "))
if number >= 0:
    print("Square root:", sqrt(number))
if factorial_number >= 0:
    print("Factorial:", factorial(factorial_number))
