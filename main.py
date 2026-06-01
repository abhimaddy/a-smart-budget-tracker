# A SMART BUDGET TRACKER

# STEP:- 1 GET USER INCOME
income = float(input("Enter your income: "))

# STEP:- 2 GET THE USER'S EXPENSES
rent = float(input("Enter your rent payment: "))
food = float(input("Enter your food payment: "))
entertainment = float(input("Enter your entertainment cost: "))
transportation = float(input("Enter your transportation cost: "))
other = float(input("Enter your other payment: "))


# STEP:- 3 CALCULATE TOTAL EXPENSES
total_expenses = rent + food + entertainment + transportation + other


# STEP:- 4 CALCULATE REMAINING BALANCE
remaining_balance = income - total_expenses

# STEP:- 5 DISPLAY SUMMERY OF EXPENSES
print("\n SUMMERY OF EXPENSES \n")
print(f"Total income: {income}")
print(f"Total expenses {total_expenses}")
print(f"Remaining balance: {remaining_balance}")

# STEP 6 GIVE FEEDBACK 

if remaining_balance > 0:
    print("good job")
elif remaining_balance == 0:
    print("Not good")
else:
    print("You are in loss.")