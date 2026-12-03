def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    return "Odd"

number = int(input("Enter an integer: "))
print(even_or_odd(number))
