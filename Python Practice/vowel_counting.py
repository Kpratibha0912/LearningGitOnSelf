text = input("Enter a string: ")
vowels = "aeiou"
count_vowels = 0

for char in text:
    if char.lower() in vowels:
        count_vowels += 1

print(f"The number of vowels in the {text} is: {count_vowels}")