#CHECK WHETHER A NUMBER IS POSITIVE OR NEGATIVE
n = int(input("Enter number: "))
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")

#CHECK WHETHER A PERSON IS ELIGIBLE TO VOTE
age = int(input("Enter age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")

#ENTER TWO NUMBERS AND PRINT THE GREATER NUMBER
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print(a)
elif b > a:
    print(b)
else:
    print("Both are equal")

#CHECK WHETHER A NUMBER IS EVEN OR ODD
n = int(input("Enter number: "))
if n % 2 == 0:
    print("Even")
else:
    print("Odd")

#DISPLAY GRADE BASED ON MARKS
mark = int(input("Enter mark: "))
if mark >= 90:
    print("A Grade")
elif mark >= 75:
    print("B Grade")
elif mark >= 50:
    print("C Grade")
else:
    print("Fail")

#CHECK WHETHER A CHARACTER IS VOWEL OR CONSONANT
ch = input("Enter character: ").lower()
if ch in "aeiou":
    print("Vowel")
else:
    print("Consonant")

#ENTER THREE NUMBERS AND PRINT THE LARGEST
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
if a >= b and a >= c:
    print(a)
elif b >= a and b >= c:
    print(b)
else:
    print(c)

#CHECK WHETHER A YEAR IS A LEAP YEAR
year = int(input("Enter year: "))
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")

#DISPLAY TEMPERATURE CATEGORY
temp = float(input("Enter temperature: "))
if temp > 35:
    print("Extreme temp")
elif temp >= 20:
    print("Warm")
else:
    print("Cold")

#CHECK WHETHER A NUMBER IS DIVISIBLE BY 5 OR 3 OR BOTH
n = int(input("Enter number: "))
if n % 5 == 0 and n % 3 == 0:
    print("Both")
elif n % 5 == 0:
    print("Divisible by 5")
elif n % 3 == 0:
    print("Divisible by 3")
else:
    print("Neither")


#CHECK WHETHER A CHARACTER IS UPPERCASE LOWERCASE DIGIT OR SPECIAL CHARACTER
ch = input("Enter character: ")
if ch.isupper():
    print("Uppercase")
elif ch.islower():
    print("Lowercase")
elif ch.isdigit():
    print("Digit")
else:
    print("Special character")

#CALCULATE INCOME TAX
income = float(input("Enter income: "))
if income <= 250000:
    tax = 0
elif income <= 500000:
    tax = income * 0.05
elif income <= 1000000:
    tax = income * 0.20
else:
    tax = income * 0.30
print("Tax:", tax)

#CHECK WHETHER THREE SIDES CAN FORM A TRIANGLE
a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))
if a + b > c and a + c > b and b + c > a:
    print("Triangle can be formed")
else:
    print("Triangle cannot be formed")

#IDENTIFY THE TYPE OF TRIANGLE
a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))
if a + b > c and a + c > b and b + c > a:
    if a == b and b == c:
        print("Equilateral")
    elif a == b or b == c or a == c:
        print("Isosceles")
    else:
        print("Scalene")
else:
    print("Invalid triangle")

#CHECK USERNAME AND PASSWORD
username = input("Enter username: ")
password = input("Enter password: ")
if username == "admin" and password == "1234":
    print("Login Successful")
elif username == "admin":
    print("Incorrect Password")
else:
    print("User Not Found")

#CREATE A SIMPLE CALCULATOR
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator: ")
if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    if b != 0:
        print(a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator")

#CREATE A MENU DRIVEN PROGRAM
print("1. Check Even/Odd")
print("2. Find Largest")
print("3. Check Leap Year")
print("4. Exit")
ch = int(input("Enter choice: "))
if ch == 1:
    n = int(input("Enter number: "))
    if n % 2 == 0:
        print("Even")
    else:
        print("Odd")
elif ch == 2:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    if a > b:
        print(a)
    elif b > a:
        print(b)
    else:
        print("Both are equal")
elif ch == 3:
    year = int(input("Enter year: "))
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        print("Leap year")
    else:
        print("Not a leap year")
elif ch == 4:
    print("Exit")
else:
    print("Invalid choice")

#CALCULATE BMI AND DISPLAY CATEGORY
weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in meters: "))
bmi = weight / (height * height)
print("BMI:", bmi)
if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal")
elif bmi < 30:
    print("Overweight")
else:
    print("Obese")

#CALCULATE DISCOUNT ON PURCHASE
amount = float(input("Enter purchase amount: "))
if amount >= 5000:
    discount = amount * 0.20
elif amount >= 2000:
    discount = amount * 0.10
else:
    discount = 0
print("Discount:", discount)
print("Final amount:", amount - discount)

#CHECK STUDENT RESULT BASED ON THREE SUBJECTS
m1 = int(input("Enter first mark: "))
m2 = int(input("Enter second mark: "))
m3 = int(input("Enter third mark: "))
if m1 >= 35 and m2 >= 35 and m3 >= 35:
    avg = (m1 + m2 + m3) / 3
    print("Pass")
    if avg >= 75:
        print("Distinction")
    elif avg >= 60:
        print("First Class")
    elif avg >= 50:
        print("Second Class")
    else:
        print("Pass Class")
else:
    print("Fail")

