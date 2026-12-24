print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))

amount_with_tip = bill * tip/100 + bill
each_person_contribution = amount_with_tip/people
rounded_amount = round(each_person_contribution, 2)

print(f"Each person should pay ${rounded_amount}")



