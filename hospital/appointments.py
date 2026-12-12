#TASK 5: CREATE HOSPITAL MANAGEMENT SYSTEM.

appointments = []

def book_appointment():
    patient = input("Enter patient name: ")
    doctor = input("Enter doctor name: ")
    date = input("Enter appointment date: ")

    appointment = {
        "patient": patient,
        "doctor": doctor,
        "date": date
    }

    appointments.append(appointment)
    print("Appointment booked successfully.")

def display_appointments():
    for appointment in appointments:
        print(appointment)

def cancel_appointment():
    patient = input("Enter patient name: ")

    for appointment in appointments:
        if appointment["patient"] == patient:
            appointments.remove(appointment)
            print("Appointment cancelled.")
            return

    print("Appointment not found.")