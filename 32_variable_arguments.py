def variable_arguments(*args):
    return sum(args)

values = [float(value) for value in input("Enter numbers separated by spaces: ").split()]
print("Sum:", variable_arguments(*values))
