import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

# rock scissors - rock wins
# rock paper - paper wins
# paper scissors - scissors wins
game = [rock, paper, scissors]

user_input = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors: "))
computer_choice = random.randint(0,2)

print(game[user_input])
print(f"Computer chose: \n{game[computer_choice]}")

if user_input not in [0,1,2]:
    print("You entered an invalid number, you lose!")
elif user_input == computer_choice:
    print("Game Draw!")
elif user_input == 0 and computer_choice == 1:
    print("You lose!")
elif user_input == 1 and computer_choice == 0:
    print("You win!")
elif user_input == 0 and computer_choice == 2:
    print("You Win!")
elif user_input == 2 and computer_choice == 0:
    print("You lose!")
elif user_input == 1 and computer_choice == 2:
    print("You lose!")
elif user_input == 2 and computer_choice == 1:
    print("You Win!")
