def factorial(number):
    if number < 0:
        return None
    if number == 0:
        return 1
    result = 1
    for i in range(1, number + 1):
        result *= i
    return result

number = int(input("Enter a non-negative integer: "))
result = factorial(number)
if result is None:
    print("Factorial is not defined for negative numbers")
else:
    print("Factorial:", result)
