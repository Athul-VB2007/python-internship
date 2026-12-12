
#TASK 4: CREATE FACULTY MANAGEMENT FUNCTIONS.

faculty=[]

def add_faculty():
    """Add faculty."""
    name=input("Enter faculty name: ")
    subject=input("Enter subject: ")
    faculty.append({"name":name,"subject":subject})
    print("Faculty added")

def display_faculty():
    """Display faculty."""
    for f in faculty:
        print(f)

def search_faculty():
    """Search faculty."""
    name=input("Enter faculty name: ")
    for f in faculty:
        if f["name"]==name:
            print(f)
            return
    print("Faculty not found")
