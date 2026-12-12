
#TASK 3: CREATE A SIMPLE CALCULATOR USING FUNCTIONS, IF-ELSE AND WHILE LOOP.

def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b==0:
        return "Cannot divide by zero"
    return a/b

while True:
    print("\n1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Exit")

    choice=int(input("Enter choice: "))

    if choice==5:
        break

    if choice>=1 and choice<=4:
        a=float(input("Enter first number: "))
        b=float(input("Enter second number: "))

        if choice==1:
            print("Result:",add(a,b))
        elif choice==2:
            print("Result:",subtract(a,b))
        elif choice==3:
            print("Result:",multiply(a,b))
        elif choice==4:
            print("Result:",divide(a,b))
    else:
        print("Invalid choice")
