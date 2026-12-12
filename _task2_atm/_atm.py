
#TASK 2: CREATE AN ATM MACHINE USING FUNCTIONS, IF-ELSE AND WHILE LOOP.

balance=5000
pin=1234

def check_balance():
    print("Current balance:",balance)

def deposit_money():
    global balance
    amount=int(input("Enter amount: "))
    if amount>0:
        balance+=amount
        print("Amount deposited")
    else:
        print("Invalid amount")

def withdraw_money():
    global balance
    amount=int(input("Enter amount: "))
    if amount<=0:
        print("Invalid amount")
    elif amount<=balance:
        balance-=amount
        print("Please collect your cash")
    else:
        print("Insufficient balance")

def change_pin():
    global pin
    old=int(input("Enter old PIN: "))
    if old==pin:
        pin=int(input("Enter new PIN: "))
        print("PIN changed")
    else:
        print("Incorrect PIN")

while True:
    print("\n1.Check Balance")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Change PIN")
    print("5.Exit")

    choice=int(input("Enter choice: "))

    if choice==1:
        check_balance()
    elif choice==2:
        deposit_money()
    elif choice==3:
        withdraw_money()
    elif choice==4:
        change_pin()
    elif choice==5:
        break
    else:
        print("Invalid choice")
