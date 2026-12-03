def sum_and_product(a, b):
    return a + b, a * b

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
sum_value, product_value = sum_and_product(a, b)
print("Sum:", sum_value)
print("Product:", product_value)
