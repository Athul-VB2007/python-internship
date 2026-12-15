#TASK 5: CREATE HOSPITAL MANAGEMENT SYSTEM.

doctors = []

def add_doctor():
    name = input("Enter doctor name: ")
    specialization = input("Enter specialization: ")

    doctor = {"name": name, "specialization": specialization}
    doctors.append(doctor)
    print("Doctor added successfully.")

def display_doctors():
    for doctor in doctors:
        print(doctor)

def search_doctor():
    name = input("Enter doctor name: ")

    for doctor in doctors:
        if doctor["name"] == name:
            print(doctor)
            return

    print("Doctor not found.")