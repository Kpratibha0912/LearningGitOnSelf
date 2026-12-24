from art import *

print(logo)
def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2


""" Add these 4 functions to dictionary as values, with keys = "+", "-", "*", "/" """

addition = add
subtraction = subtract
multiplication = multiply
division = divide

"""Create an empty dictionary and add the key values into it"""
operations = {"+": addition, "-": subtraction, "*": multiplication, "/": division}
# print(operations["*"](4, 8))

"""Final Project"""


continue_working = True
result = 0
first_number = float(input("Enter the first number: "))
operation = input("'+'\n'-'\n'*'\n'/'\nPick an operation:")
second_number = float(input("Enter the second number: "))
def initial_process(first_number, operation, second_number):
    global result
    if operation == "+":
        result = operations["+"](first_number, second_number)
        print(f"{first_number} + {second_number} = {result}")
    elif operation == "-":
        result = operations["-"](first_number, second_number)
        print(f"{first_number} - {second_number} = {result}")
    elif operation == "*":
        result = operations["*"](first_number, second_number)
        print(f"{first_number} * {second_number} = {result}")
    elif operation == "/":
        result = operations["/"](first_number, second_number)
        print(f"{first_number} / {second_number} = {result}")
    else:
        print("Please enter a valid operation")
    # user_choice = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation: ")
    return result
final_result = initial_process(first_number, operation, second_number)

while continue_working:
    user_choice = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation: ").lower()
    if user_choice == "y":
        # first_number = final_result
        operation = input("'+'\n'-'\n'*'\n'/'\nPick an operation:")
        second_number = float(input("Enter the second number: "))
        initial_process(final_result, operation, second_number)
    else:
        first_number = float(input("Enter the first number: "))
        operation = input("'+'\n'-'\n'*'\n'/'\nPick an operation:")
        second_number = float(input("Enter the second number: "))
        initial_process(first_number, operation, second_number)



