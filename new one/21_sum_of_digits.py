def sum_of_digits(number):
    return sum(int(digit) for digit in str(abs(number)))

number = int(input("Enter an integer: "))
print("Sum of digits:", sum_of_digits(number))
