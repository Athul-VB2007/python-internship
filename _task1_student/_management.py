
#TASK 1: CREATE A STUDENT MANAGEMENT SYSTEM USING LISTS, DICTIONARIES, TUPLES, FUNCTIONS AND LOOPS.

students=[]

def add_student():
    name=input("Enter name: ")
    age=int(input("Enter age: "))
    marks=tuple(map(int,input("Enter 3 marks: ").split()))
    student={"name":name,"age":age,"marks":marks}
    students.append(student)
    print("Student added successfully")

def display_students():
    for s in students:
        print(s)

def average_marks():
    for s in students:
        avg=sum(s["marks"])/len(s["marks"])
        print(s["name"],"Average:",avg)

def find_topper():
    if len(students)==0:
        print("No students found")
        return
    topper=students[0]
    for s in students:
        if sum(s["marks"])>sum(topper["marks"]):
            topper=s
    print("Topper:",topper["name"])

while True:
    print("\n1.Add Student")
    print("2.Display Students")
    print("3.Average Marks")
    print("4.Find Topper")
    print("5.Exit")

    choice=int(input("Enter choice: "))

    if choice==1:
        add_student()
    elif choice==2:
        display_students()
    elif choice==3:
        average_marks()
    elif choice==4:
        find_topper()
    elif choice==5:
        break
    else:
        print("Invalid choice")
