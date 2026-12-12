
#TASK 4: CREATE STUDENT RESULT MANAGEMENT FUNCTIONS.

results=[]

def add_result():
    """Add student result."""
    name=input("Enter student name: ")
    marks=int(input("Enter marks: "))
    results.append({"name":name,"marks":marks})
    print("Result added")

def display_results():
    """Display results."""
    for r in results:
        print(r)

def calculate_average():
    """Calculate average marks."""
    if len(results)==0:
        print("No results found")
        return
    total=0
    for r in results:
        total+=r["marks"]
    print("Average:",total/len(results))
