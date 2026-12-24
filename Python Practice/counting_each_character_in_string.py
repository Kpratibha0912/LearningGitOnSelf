# Need to look into this

text_string = input("Enter a string: ")

for char in text_string:

    if text_string.count(char)>1:
        print(f"Character {char} appears {text_string.count(char)} times")
    else:
        print(f"Character {char} appears only once")