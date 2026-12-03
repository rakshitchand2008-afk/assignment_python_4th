def simple_interest(principal, rate, time):
    return principal * rate * time / 100

principal = float(input("Enter principal amount: "))
rate = float(input("Enter annual interest rate: "))
time = float(input("Enter time in years: "))
print("Simple interest:", simple_interest(principal, rate, time))
