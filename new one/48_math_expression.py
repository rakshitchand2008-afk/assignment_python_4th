import math

x = float(input("Enter a positive value for x: "))
if x > 0:
    expression_value = math.sqrt(x ** 2 + 16) + math.log(x)
    print("Expression value:", expression_value)
else:
    print("x must be positive")
