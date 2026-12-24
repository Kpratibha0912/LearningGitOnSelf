def find_duplicates(string):
    duplicates = []
    for i in string:
        if string.count(i)>1:
            if i not in duplicates:
                duplicates.append(i)
    print(f"The duplicate characters in the string are: {duplicates}")

string = input("Enter a string: ")
find_duplicates(string)
