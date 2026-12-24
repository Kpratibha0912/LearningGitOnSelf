# # Functions with input
#
# def greet_with_name(name):
#     print(f"Hello {name}")
#     print(f"How do you do {name}?")
#
#
# greet_with_name("Jack Bauer")
#
# def greet_with(name, location):
#     print(f"Hello {name}")
#     print(f"What is it like in {location}?")
#
# greet_with("Ross Geller", "New York")
# greet_with(name = "Rachel Green", location = "New York")

true_letters = ["t", "r", "u", "e"]
love_letters = ["l", "o", "v", "e"]
# name1 = "Kanye West"
# name2 = "Kim Kardashian"
# true_count = 0
# love_count = 0

def find_true_letters_count(name1,name2):
    name1_true_count = 0
    name2_true_count = 0
    for letters in true_letters:
        for i in range(len(name1)):
            if name1[i] == letters:
                name1_true_count += 1

        for i in range(len(name2)):
            if name2[i] == letters:
                name2_true_count += 1

    return name1_true_count + name2_true_count

def find_love_letters_count(name1, name2):
    name1_love_count = 0
    name2_love_count = 0

    for letter in love_letters:
        for i in range(len(name1)):
            if name1[i] == letter:
                name1_love_count += 1

        for i in range(len(name2)):
            if name2[i] == letter:
                name2_love_count += 1
    return name1_love_count + name2_love_count


def calculate_love_count(name1, name2):
    true_count = find_true_letters_count(name1, name2)
    love_count = find_love_letters_count(name1, name2)
    print(f"{true_count}{love_count}")

calculate_love_count("Kanye West", "Kim Kardashian")



