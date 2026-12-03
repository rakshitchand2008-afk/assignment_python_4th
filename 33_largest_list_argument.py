def largest_from_list(values):
    return max(values)

values = [float(value) for value in input("Enter numbers separated by spaces: ").split()]
print("Largest:", largest_from_list(values))
