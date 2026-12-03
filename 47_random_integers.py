import random

count = int(input("Enter how many random integers to generate: "))
minimum = int(input("Enter the minimum value: "))
maximum = int(input("Enter the maximum value: "))
numbers = [random.randint(minimum, maximum) for _ in range(count)]
print("Random integers:", numbers)
