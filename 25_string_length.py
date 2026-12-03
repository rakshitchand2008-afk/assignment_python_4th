def string_length(text):
    length = 0
    for _ in text:
        length += 1
    return length

text = input("Enter a string: ")
print("String length:", string_length(text))
