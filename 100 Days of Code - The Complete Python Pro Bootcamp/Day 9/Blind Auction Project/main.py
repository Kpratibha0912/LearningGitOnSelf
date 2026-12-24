from art import logo

# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary


print(logo)
bidders_dictionary = {}
taking_input = True
while taking_input:
    user_name = input("What is your name? ")
    user_bid = int(input("What is your bid? "))
    bidders_dictionary[user_name] = user_bid
    other_bidders = input("Are there any other bidders? Type 'yes' or 'no': ").lower()
    if other_bidders == "yes":
        print("\n" * 100)
    else:
        taking_input = False
print(bidders_dictionary)

value = max(bidders_dictionary.values())


def find_hightest_bidder(bidders_dictionary1):
    highest_bidder1 = ""
    for key in bidders_dictionary:
        if bidders_dictionary[key] == value:
            highest_bidder1 = key
    return highest_bidder1
highest_bidder = find_hightest_bidder(bidders_dictionary)

print(f"The winner is {highest_bidder} with a bid of ${value}")

