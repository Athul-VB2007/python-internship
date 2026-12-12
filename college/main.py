
#TASK 4: CREATE A MENU-DRIVEN COLLEGE MANAGEMENT PROGRAM USING MODULES.

from college import students
import college.faculty as faculty
from college import attendance
from college import results

while True:
    print("\n1.Add Student")
    print("2.Display Students")
    print("3.Search Student")
    print("4.Add Faculty")
    print("5.Display Faculty")
    print("6.Search Faculty")
    print("7.Mark Attendance")
    print("8.Display Attendance")
    print("9.Add Result")
    print("10.Display Results")
    print("11.Calculate Average")
    print("12.Exit")

    choice=int(input("Enter choice: "))

    if choice==1:
        students.add_student()
    elif choice==2:
        students.display_students()
    elif choice==3:
        students.search_student()
    elif choice==4:
        faculty.add_faculty()
    elif choice==5:
        faculty.display_faculty()
    elif choice==6:
        faculty.search_faculty()
    elif choice==7:
        attendance.mark_attendance()
    elif choice==8:
        attendance.display_attendance()
    elif choice==9:
        results.add_result()
    elif choice==10:
        results.display_results()
    elif choice==11:
        results.calculate_average()
    elif choice==12:
        break
    else:
        print("Invalid choice")
