def largest_element(values):
    return max(values)

values = [float(value) for value in input("Enter numbers separated by spaces: ").split()]
print("Largest element:", largest_element(values))
