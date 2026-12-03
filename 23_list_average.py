def average(values):
    return sum(values) / len(values) if values else 0

values = [float(value) for value in input("Enter numbers separated by spaces: ").split()]
print("Average:", average(values))
