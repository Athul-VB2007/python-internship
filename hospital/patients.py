#TASK 5: CREATE HOSPITAL MANAGEMENT SYSTEM.

patients = []

def add_patient():
    name = input("Enter patient name: ")
    age = int(input("Enter age: "))
    disease = input("Enter disease: ")

    patient = {"name": name, "age": age, "disease": disease}
    patients.append(patient)
    print("Patient added successfully.")

def display_patients():
    for patient in patients:
        print(patient)

def search_patient():
    name = input("Enter patient name to search: ")

    for patient in patients:
        if patient["name"] == name:
            print(patient)
            return

    print("Patient not found.")

def remove_patient():
    name = input("Enter patient name to remove: ")

    for patient in patients:
        if patient["name"] == name:
            patients.remove(patient)
            print("Patient removed.")
            return

    print("Patient not found.")