import math as m

number = float(input("Enter a number: "))
if number >= 0:
    print("Square root:", m.sqrt(number))
else:
    print("Square root is not defined for negative numbers")
