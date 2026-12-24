import random

import art
from art import *
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
user_choice = input("Do you want to play the game? Type 'y' or 'n': ").lower()
computer_choice = random.randint(1,11)


def initial_cards():
    user_cards = []
    # current_score = 0
    for i in range(0, 2):
        cards_picked = random.randint(1, 11)
        user_cards.append(cards_picked)
    return user_cards

def calculate_score(card_list):
    current_score = sum(card_list)
    return current_score

def adding_cards(current_cards):
    # calculate_score()
    # print(f"\tComputer's first card: {computer_choice}")
    add_cards = input("Type 'y' to add another card, type 'n' to pass: ").lower()
    if add_cards == "y":
        current_cards.append(random.randint(1, 11))
        current_score = calculate_score(current_cards)
        print(f"\tYour cards: {current_cards}, current score: {current_score}")
        print(f"\tComputer's first card: {computer_choice}")

if user_choice == "y":
    print(art.logo)
    starting_cards = initial_cards()
    initial_score = calculate_score(starting_cards)
    print(f"\tYour cards: {starting_cards}, current score: {initial_score}")
    print(f"\tComputer's first card: {computer_choice}")


