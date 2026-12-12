#TASK 6: CREATE BANK MANAGEMENT SYSTEM.

customers = []

def add_customer():
    name = input("Enter customer name: ")
    age = int(input("Enter customer age: "))
    phone = input("Enter phone number: ")

    customer = {
        "name": name,
        "age": age,
        "phone": phone
    }

    customers.append(customer)
    print("Customer added successfully.")

def display_customers():
    for customer in customers:
        print(customer)

def search_customer():
    name = input("Enter customer name: ")

    for customer in customers:
        if customer["name"] == name:
            print(customer)
            return

    print("Customer not found.")
