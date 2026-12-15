
#TASK 6: CREATE A MENU-DRIVEN BANK MANAGEMENT PROGRAM USING MODULES.

from bank import accounts
import bank.customers as customers
from bank import transactions
from bank import loans

while True:
    print("\n1.Create Account")
    print("2.Display Accounts")
    print("3.Search Account")
    print("4.Delete Account")
    print("5.Add Customer")
    print("6.Display Customers")
    print("7.Search Customer")
    print("8.Deposit")
    print("9.Withdraw")
    print("10.Transfer Money")
    print("11.Display Transactions")
    print("12.Apply Loan")
    print("13.Display Loans")
    print("14.Calculate Loan")
    print("15.Exit")

    choice=int(input("Enter choice: "))

    if choice==1:
        accounts.create_account()
    elif choice==2:
        accounts.display_accounts()
    elif choice==3:
        accounts.search_account()
    elif choice==4:
        accounts.delete_account()
    elif choice==5:
        customers.add_customer()
    elif choice==6:
        customers.display_customers()
    elif choice==7:
        customers.search_customer()
    elif choice==8:
        transactions.deposit()
    elif choice==9:
        transactions.withdraw()
    elif choice==10:
        transactions.transfer_money()
    elif choice==11:
        transactions.display_transactions()
    elif choice==12:
        loans.apply_loan()
    elif choice==13:
        loans.display_loans()
    elif choice==14:
        loans.calculate_loan()
    elif choice==15:
        break
    else:
        print("Invalid choice")
