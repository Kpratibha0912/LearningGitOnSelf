reversed_string = ""
text = input("Enter the string to be reversed: ")

for characters in text:
    reversed_string = characters + reversed_string

print(f"The reversed string is: {reversed_string}")
print(text[::-1])