#LOWER()
text = "HELLO WORLD"
print(text.lower())

#UPPER()
text = "hello world"
print(text.upper())

#COUNT()
text = "banana"
print(text.count("a"))

#FIND()
text = "Python Programming"
print(text.find("P"))

#REPLACE()
text = "I love Python"
print(text.replace("Python", "Java"))

#TITLE()
text = "hello world"
print(text.title())

#STRIP()
text = "   hello world   "
print(text.strip())

#IN
text = "I love Python"
print("Python" in text)

#F-STRING
name = "Athul"
age = 20
print(f"My name is {name}")
print(f"My age is {age}")

#REVERSE STRING
text = "Python"
print(text[::-1])

#COUNT CHARACTERS WITHOUT SPACES
text = "   Python   "
text = text.replace(" ", "")
print(len(text))


#SPLIT()
text = "Python is amazing"
print(text.split())


#SPLIT USING COMMA
fruits = "apple,mango,orange"
print(fruits.split(","))


#INPUT AND F-STRING
name = input("Enter your name: ")
age = input("Enter your age: ")
print(f"My name is {name} and I am {age} years old.")