import random

from art import *
from game_data import *

a = random.choice(data)
b = random.choice(data)

print(logo)
def print_format(a,b):
    print(f"Compare A: {a['name']}, a {a['description']}, from {a['country']}")
    print(vs)
    print(f"Against B: {b['name']}, a {b['description']}, from {b['country']}")

def comparison(a,b):
    current_score = 0
    game = True
    while game:
        print_format(a,b)
        user_choice = input("Who has more followers? Type 'A' or 'B': ").lower()
        if a['follower_count'] == b['follower_count']:
            return
        if user_choice == 'a'and a['follower_count'] > b['follower_count']:
            current_score += 1
            print(f"You are right! Your current score is {current_score}")
            b = random.choice(data)
        elif user_choice == 'b'and (b['follower_count'] > a['follower_count']):
            current_score += 1
            print(f"You are right! Your current score is {current_score}")
            a = b
            b = random.choice(data)
        else:
            print(f"Sorry! that's wrong. Your score is {current_score}")
            game = False

comparison(a,b)


