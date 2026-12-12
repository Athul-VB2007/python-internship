#TASK 6: CREATE BANK MANAGEMENT SYSTEM.

from bank import accounts
from bank import customers
from bank import transactions
from bank import loans

print("BANK MANAGEMENT SYSTEM STARTED")

while True:
    print("\n----- BANK MANAGEMENT SYSTEM -----")
    print("1. Create Account")
    print("2. Display Accounts")
    print("3. Search Account")
    print("4. Add Customer")
    print("5. Display Customers")
    print("6. Search Customer")
    print("7. Deposit Money")
    print("8. Withdraw Money")
    print("9. Check Balance")
    print("10. Apply Loan")
    print("11. Display Loans")
    print("12. Search Loan")
    print("13. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        accounts.create_account()

    elif choice == "2":
        accounts.display_accounts()

    elif choice == "3":
        accounts.search_account()

    elif choice == "4":
        customers.add_customer()

    elif choice == "5":
        customers.display_customers()

    elif choice == "6":
        customers.search_customer()

    elif choice == "7":
        transactions.deposit()

    elif choice == "8":
        transactions.withdraw()

    elif choice == "9":
        transactions.check_balance()

    elif choice == "10":
        loans.apply_loan()

    elif choice == "11":
        loans.display_loans()

    elif choice == "12":
        loans.search_loan()

    elif choice == "13":
        print("Thank you for using Bank Management System.")
        break

    else:
        print("Invalid choice. Try again.")
