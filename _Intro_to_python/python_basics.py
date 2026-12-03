
#PRINTING
print("Hello World")

#VARIABLES
name = "Athul"
age = 20
height = 5.8

print(name)
print(age)
print(height)

#DATA TYPES
print(type(name))
print(type(age))
print(type(height))

#INTEGERS AND FLOATS
a = 10
b = 3.5

print(type(a))
print(type(b))

#ARITHMETIC OPERATORS
a = 15
b = 4

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)

#ORDER OF OPERATIONS
print(2 + 10 * 10 + 3)
print(2 + 10 * (10 + 3))

#BOOLEAN
is_student = True
print(is_student)
print(type(is_student))

#COMPARISON OPERATORS
x = 10
y = 20

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= 10)
print(y <= 15)

#LOGICAL OPERATORS
print(x < 15 and y > 10)
print(x > 15 or y > 10)
print(not x > 5)

#INPUT
name = input("Enter your name: ")
print(name)

#TYPE CASTING
number = "10"
number = int(number)
print(number + 5)

price = 25
price = str(price)
print(type(price))

#AREA AND PERIMETER OF A RECTANGLE
length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))

area = length * breadth
perimeter = 2 * (length + breadth)

print("Area:", area)
print("Perimeter:", perimeter)

#SWAPPING TWO NUMBERS
a = int(input("Enter a: "))
b = int(input("Enter b: "))

a, b = b, a

print("a =", a)
print("b =", b)
