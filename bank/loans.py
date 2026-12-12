#TASK 6: CREATE BANK MANAGEMENT SYSTEM.

loans = []

def apply_loan():
    name = input("Enter customer name: ")
    amount = float(input("Enter loan amount: "))
    loan_type = input("Enter loan type: ")

    loan = {
        "name": name,
        "amount": amount,
        "loan_type": loan_type
    }

    loans.append(loan)
    print("Loan application submitted.")

def display_loans():
    for loan in loans:
        print(loan)

def search_loan():
    name = input("Enter customer name: ")

    for loan in loans:
        if loan["name"] == name:
            print(loan)
            return

    print("Loan not found.")
