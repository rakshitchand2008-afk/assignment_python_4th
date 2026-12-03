from math_package.arithmetic import add, subtract
from math_package.geometry import area_of_circle

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
radius = float(input("Enter the circle radius: "))
print("Addition:", add(a, b))
print("Subtraction:", subtract(a, b))
print("Circle area:", area_of_circle(radius))
