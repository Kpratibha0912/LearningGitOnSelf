import random

from art import logo

EASY_LEVEL_ATTEMPTS = 10
HARD_LEVEL_ATTEMPTS = 5

def validate_answer(answer, actual_number, attempts):
    if answer > actual_number:
        print("Too high.")
        return attempts - 1
    elif answer < actual_number:
        print("Too low.")
        return attempts - 1
    else:
        print(f"You win! The correct number was {actual_number}")

def set_difficulty(difficulty_level):
    if difficulty_level == "easy":
        return EASY_LEVEL_ATTEMPTS
    else:
        return HARD_LEVEL_ATTEMPTS

def game():
    print(logo)
    print("Welcome to the Number Guessing Game!")
    print("I am thinking of a number between 1 and 100.")
    random_number = random.randint(1, 100)
    print(random_number)
    difficulty = input("Choose the difficulty level. Type 'easy' or 'hard': ").lower()
    number_of_attempts = set_difficulty(difficulty)

    guessed_number = 0
    while guessed_number != random_number:
        print(f"You have {number_of_attempts} attempts left to guess the number.")
        guessed_number = int(input("Make a guess: "))

        number_of_attempts = validate_answer(guessed_number, random_number, number_of_attempts)
        if number_of_attempts == 0:
            print("You are out of guesses, try again.")
            return
        elif guessed_number != random_number:
            print("Guess again.")

game()







