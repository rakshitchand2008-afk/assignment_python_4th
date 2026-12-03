def count_vowels(text):
    return sum(1 for character in text.lower() if character in "aeiou")

text = input("Enter a string: ")
print("Vowel count:", count_vowels(text))
