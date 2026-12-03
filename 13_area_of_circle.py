import math

def area_of_circle(radius):
    return math.pi * radius ** 2

radius = float(input("Enter the radius: "))
print("Area:", area_of_circle(radius))
