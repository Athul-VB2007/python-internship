#TASK 6: CREATE BANK MANAGEMENT SYSTEM.

from bank import accounts

def deposit():
    number = input("Enter account number: ")

    for account in accounts.accounts:
        if account["account_number"] == number:
            amount = float(input("Enter deposit amount: "))

            if amount > 0:
                account["balance"] += amount
                print("Amount deposited successfully.")
                return

            print("Invalid amount.")
            return

    print("Account not found.")

def withdraw():
    number = input("Enter account number: ")

    for account in accounts.accounts:
        if account["account_number"] == number:
            amount = float(input("Enter withdrawal amount: "))

            if amount > 0 and amount <= account["balance"]:
                account["balance"] -= amount
                print("Amount withdrawn successfully.")
            else:
                print("Insufficient balance or invalid amount.")

            return

    print("Account not found.")

def check_balance():
    number = input("Enter account number: ")

    for account in accounts.accounts:
        if account["account_number"] == number:
            print("Current balance:", account["balance"])
            return

    print("Account not found.")
