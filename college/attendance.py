
#TASK 4: CREATE ATTENDANCE MANAGEMENT FUNCTIONS.

attendance=[]

def mark_attendance():
    """Mark attendance."""
    name=input("Enter student name: ")
    status=input("Enter Present or Absent: ")
    attendance.append({"name":name,"status":status})
    print("Attendance marked")

def display_attendance():
    """Display attendance."""
    for a in attendance:
        print(a)
