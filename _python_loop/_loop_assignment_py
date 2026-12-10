#PRINT NUMBERS FROM 1 TO 10
for i in range(1, 11):
    print(i)

#PRINT EVEN NUMBERS FROM 2 TO 20
for i in range(2, 21, 2):
    print(i)

#PRINT ODD NUMBERS FROM 1 TO 15
for i in range(1, 16, 2):
    print(i)

#PRINT MULTIPLICATION TABLE OF 5
for i in range(1, 11):
    print(5, "x", i, "=", 5*i)

#PRINT EACH CHARACTER OF PYTHON ON A NEW LINE
text = "Python"
for i in text:
    print(i)

#FIND THE SUM OF NUMBERS FROM 1 TO 10
total = 0
for i in range(1, 11):
    total = total + i
print(total)

#PRINT SQUARES OF NUMBERS FROM 1 TO 10
for i in range(1, 11):
    print(i*i)

#COUNT HOW MANY TIMES A APPEARS IN BANANA
text = "banana"
count = 0
for i in text:
    if i == "a":
        count = count + 1
print(count)

#PRINT ALL ITEMS IN A LIST
items = ["Book", "Pen", "Pencil", "Eraser"]
for i in items:
    print(i)

#PRINT NUMBERS FROM 10 TO 1
for i in range(10, 0, -1):
    print(i)


#REVERSE THE DIGITS OF A NUMBER
n = int(input("Enter number: "))
rev = 0
for i in str(n):
    rev = int(i) + rev*10
print(rev)

#CHECK WHETHER A NUMBER IS ARMSTRONG
n = int(input("Enter number: "))
total = 0
for i in str(n):
    total = total + int(i)**len(str(n))
if total == n:
    print("Armstrong")
else:
    print("Not Armstrong")

#CHECK WHETHER A NUMBER IS PALINDROME
n = int(input("Enter number: "))
if str(n) == str(n)[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

#COUNT THE NUMBER OF DIGITS
n = int(input("Enter number: "))
count = 0
for i in str(abs(n)):
    count = count + 1
print(count)

#FIND THE SUM OF DIGITS
n = int(input("Enter number: "))
total = 0
for i in str(abs(n)):
    total = total + int(i)
print(total)

#FIND THE LARGEST DIGIT
n = int(input("Enter number: "))
largest = 0
for i in str(abs(n)):
    if int(i) > largest:
        largest = int(i)
print(largest)

#FIND THE SUM OF ALL EVEN NUMBERS IN A RANGE
a = int(input("Enter start: "))
b = int(input("Enter end: "))
total = 0
for i in range(a, b+1):
    if i % 2 == 0:
        total = total + i
print(total)

#PRINT ALL LEAP YEARS BETWEEN TWO YEARS
a = int(input("Enter start year: "))
b = int(input("Enter end year: "))
for i in range(a, b+1):
    if i % 400 == 0 or (i % 4 == 0 and i % 100 != 0):
        print(i)

#FIND THE AVERAGE OF N NUMBERS
n = int(input("How many numbers: "))
total = 0
for i in range(n):
    num = int(input("Enter number: "))
    total = total + num
print(total/n)

#CHECK WHETHER A NUMBER IS PRIME
n = int(input("Enter number: "))
count = 0
for i in range(1, n+1):
    if n % i == 0:
        count = count + 1
if count == 2:
    print("Prime")
else:
    print("Not Prime")

#PRINT ALL PRIME NUMBERS BETWEEN 1 AND 100
for n in range(2, 101):
    count = 0
    for i in range(1, n+1):
        if n % i == 0:
            count = count + 1
    if count == 2:
        print(n)

#FIND GCD OF TWO NUMBERS
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
gcd = 1
for i in range(1, min(a, b)+1):
    if a % i == 0 and b % i == 0:
        gcd = i
print(gcd)

#FIND LCM OF TWO NUMBERS
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
for i in range(max(a, b), a*b+1):
    if i % a == 0 and i % b == 0:
        print(i)
        break


#PRINT INCREASING STAR PATTERN
for i in range(1, 6):
    print("*" * i)

#PRINT DECREASING STAR PATTERN
for i in range(5, 0, -1):
    print("*" * i)

#PRINT INCREASING NUMBER PATTERN
for i in range(1, 6):
    for j in range(1, i+1):
        print(j, end="")
    print()

#PRINT DECREASING NUMBER PATTERN
for i in range(1, 6):
    for j in range(5, 5-i, -1):
        print(j, end="")
    print()

#PRINT STAR PYRAMID
for i in range(1, 6):
    print(" " * (5-i) + "*" * (2*i-1))

#PRINT REPEATED NUMBER PATTERN
for i in range(1, 6):
    print(str(i) * i)



#FIND FACTORIAL OF A NUMBER
n = int(input("Enter number: "))
fact = 1
i = 1
while i <= n:
    fact = fact * i
    i = i + 1
print(fact)

#GENERATE FIBONACCI SERIES UP TO N TERMS
n = int(input("Enter terms: "))
a = 0
b = 1
i = 0
while i < n:
    print(a, end=" ")
    c = a + b
    a = b
    b = c
    i = i + 1

#CHECK WHETHER A NUMBER IS ARMSTRONG
n = int(input("Enter number: "))
temp = n
total = 0
while temp > 0:
    digit = temp % 10
    total = total + digit**len(str(n))
    temp = temp // 10
if total == n:
    print("Armstrong")
else:
    print("Not Armstrong")

#CHECK WHETHER A NUMBER IS PRIME
n = int(input("Enter number: "))
i = 1
count = 0
while i <= n:
    if n % i == 0:
        count = count + 1
    i = i + 1
if count == 2:
    print("Prime")
else:
    print("Not Prime")

#PRINT ALL PRIME NUMBERS BETWEEN 1 AND N
n = int(input("Enter limit: "))
num = 2
while num <= n:
    i = 1
    count = 0
    while i <= num:
        if num % i == 0:
            count = count + 1
        i = i + 1
    if count == 2:
        print(num)
    num = num + 1

#FIND GCD OF TWO NUMBERS
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
i = 1
gcd = 1
while i <= min(a, b):
    if a % i == 0 and b % i == 0:
        gcd = i
    i = i + 1
print(gcd)

#FIND LCM OF TWO NUMBERS
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
i = max(a, b)
while True:
    if i % a == 0 and i % b == 0:
        print(i)
        break
    i = i + 1

#CONVERT DECIMAL TO BINARY
n = int(input("Enter decimal number: "))
binary = ""
if n == 0:
    binary = "0"
while n > 0:
    rem = n % 2
    binary = str(rem) + binary
    n = n // 2
print(binary)

#CONVERT BINARY TO DECIMAL
n = input("Enter binary number: ")
decimal = 0
power = 0
for i in n[::-1]:
    decimal = decimal + int(i)*(2**power)
    power = power + 1
print(decimal)

#FIND FREQUENCY OF A DIGIT IN A NUMBER
n = input("Enter number: ")
digit = input("Enter digit: ")
count = 0
for i in n:
    if i == digit:
        count = count + 1
print(count)

#REMOVE ALL ZEROS FROM A NUMBER
n = int(input("Enter number: "))
result = ""
for i in str(n):
    if i != "0":
        result = result + i
if result == "":
    result = "0"
print(result)

#COUNT EVEN AND ODD DIGITS
n = input("Enter number: ")
even = 0
odd = 0
for i in n:
    if int(i) % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1
print("Even:", even)
print("Odd:", odd)

#FIND THE SECOND LARGEST DIGIT
n = input("Enter number: ")
digits = sorted(set(n), reverse=True)
if len(digits) >= 2:
    print(digits[1])
else:
    print("No second largest digit")

#CALCULATE POWER WITHOUT BUILT IN FUNCTIONS
a = int(input("Enter base: "))
b = int(input("Enter power: "))
result = 1
i = 1
while i <= b:
    result = result * a
    i = i + 1
print(result)

#KEEP ASKING FOR NUMBERS UNTIL ZERO AND PRINT THE SUM
total = 0
while True:
    n = int(input("Enter number: "))
    if n == 0:
        break
    total = total + n
print(total)


#PRINT INCREASING STAR PATTERN
i = 1
while i <= 5:
    print("*" * i)
    i = i + 1

#PRINT DECREASING STAR PATTERN
i = 5
while i >= 1:
    print("*" * i)
    i = i - 1

#PRINT INCREASING NUMBER PATTERN
i = 1
while i <= 5:
    j = 1
    while j <= i:
        print(j, end="")
        j = j + 1
    print()
    i = i + 1

#PRINT REPEATED NUMBER PATTERN
i = 1
while i <= 5:
    print(str(i) * i)
    i = i + 1

#PRINT FLOYDS TRIANGLE
i = 1
num = 1
while i <= 5:
    j = 1
    while j <= i:
        print(num, end=" ")
        num = num + 1
        j = j + 1
    print()
    i = i + 1

#PRINT DECREASING NUMBER PATTERN
i = 5
while i >= 1:
    j = 1
    while j <= i:
        print(j, end="")
        j = j + 1
    print()
    i = i - 1

#PRINT STAR PYRAMID
i = 1
while i <= 5:
    print(" " * (5-i) + "*" * (2*i-1))
    i = i + 1

#PRINT INVERTED STAR PYRAMID
i = 5
while i >= 1:
    print(" " * (5-i) + "*" * (2*i-1))
    i = i - 1

#PRINT HOLLOW SQUARE
i = 1
while i <= 5:
    if i == 1 or i == 5:
        print("*" * 5)
    else:
        print("*" + " " * 3 + "*")
    i = i + 1

#PRINT SOLID SQUARE
i = 1
while i <= 5:
    print("*" * 5)
    i = i + 1

#PRINT ALPHABET PATTERN
i = 1
while i <= 5:
    j = 0
    while j < i:
        print(chr(65+j), end="")
        j = j + 1
    print()
    i = i + 1

#PRINT DECREASING ALPHABET PATTERN
i = 5
while i >= 1:
    j = 0
    while j < i:
        print(chr(65+j), end="")
        j = j + 1
    print()
    i = i - 1

#PRINT REPEATED NUMBER PATTERN
i = 1
while i <= 5:
    j = 1
    while j <= i:
        print(i, end=" ")
        j = j + 1
    print()
    i = i + 1

#PRINT DECREASING NUMBER PATTERN
i = 1
while i <= 5:
    j = 5
    while j >= 6-i:
        print(j, end="")
        j = j - 1
    print()
    i = i + 1

#PRINT NUMBER PYRAMID
i = 1
while i <= 5:
    print(" " * (5-i), end="")
    j = 1
    while j <= i:
        print(j, end="")
        j = j + 1
    j = i-1
    while j >= 1:
        print(j, end="")
        j = j - 1
    print()
    i = i + 1