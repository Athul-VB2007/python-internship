
#TASK 4: CREATE A COLLEGE MANAGEMENT PACKAGE WITH STUDENT FUNCTIONS.

students=[]

def add_student():
    """Add a student."""
    name=input("Enter student name: ")
    age=int(input("Enter age: "))
    students.append({"name":name,"age":age})
    print("Student added")

def display_students():
    """Display all students."""
    for s in students:
        print(s)

def search_student():
    """Search for a student."""
    name=input("Enter name: ")
    for s in students:
        if s["name"]==name:
            print(s)
            return
    print("Student not found")
