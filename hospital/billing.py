#TASK 5: CREATE HOSPITAL MANAGEMENT SYSTEM.

bills = []

def create_bill():
    patient = input("Enter patient name: ")
    amount = float(input("Enter bill amount: "))

    bill = {"patient": patient, "amount": amount}
    bills.append(bill)

    print("Bill created successfully.")

def display_bills():
    for bill in bills:
        print(bill)

def calculate_total():
    total = 0

    for bill in bills:
        total = total + bill["amount"]

    print("Total hospital collection:", total)