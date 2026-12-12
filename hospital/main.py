#TASK 5: CREATE HOSPITAL MANAGEMENT SYSTEM.

from hospital import patients
from hospital import doctors
from hospital import appointments
from hospital import billing

print("HOSPITAL MANAGEMENT SYSTEM STARTED")

while True:
    print("\n----- HOSPITAL MANAGEMENT SYSTEM -----")
    print("1. Add Patient")
    print("2. Display Patients")
    print("3. Search Patient")
    print("4. Remove Patient")
    print("5. Add Doctor")
    print("6. Display Doctors")
    print("7. Search Doctor")
    print("8. Book Appointment")
    print("9. Display Appointments")
    print("10. Cancel Appointment")
    print("11. Create Bill")
    print("12. Display Bills")
    print("13. Calculate Total Collection")
    print("14. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        patients.add_patient()

    elif choice == "2":
        patients.display_patients()

    elif choice == "3":
        patients.search_patient()

    elif choice == "4":
        patients.remove_patient()

    elif choice == "5":
        doctors.add_doctor()

    elif choice == "6":
        doctors.display_doctors()

    elif choice == "7":
        doctors.search_doctor()

    elif choice == "8":
        appointments.book_appointment()

    elif choice == "9":
        appointments.display_appointments()

    elif choice == "10":
        appointments.cancel_appointment()

    elif choice == "11":
        billing.create_bill()

    elif choice == "12":
        billing.display_bills()

    elif choice == "13":
        billing.calculate_total()

    elif choice == "14":
        print("Thank you for using Hospital Management System.")
        break

    else:
        print("Invalid choice. Try again.")