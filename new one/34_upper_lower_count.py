def count_upper_lower(text):
    uppercase = sum(1 for char in text if char.isupper())
    lowercase = sum(1 for char in text if char.islower())
    return uppercase, lowercase

text = input("Enter a string: ")
upper, lower = count_upper_lower(text)
print("Uppercase:", upper)
print("Lowercase:", lower)
