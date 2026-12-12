#TASK 6: CREATE BANK MANAGEMENT SYSTEM.

accounts = []

def create_account():
    number = input("Enter account number: ")
    name = input("Enter account holder name: ")
    balance = float(input("Enter initial balance: "))

    account = {
        "account_number": number,
        "name": name,
        "balance": balance
    }

    accounts.append(account)
    print("Account created successfully.")

def display_accounts():
    for account in accounts:
        print(account)

def search_account():
    number = input("Enter account number: ")

    for account in accounts:
        if account["account_number"] == number:
            print(account)
            return

    print("Account not found.")
