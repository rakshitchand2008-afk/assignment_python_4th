import math

def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, math.isqrt(number) + 1):
        if number % divisor == 0:
            return False
    return True

number = int(input("Enter an integer: "))
print("Prime:", is_prime(number))
