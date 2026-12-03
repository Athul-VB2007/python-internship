#CREATING STRINGS
x = 'Python Programming'
print(x)

#PRINTING STRINGS
print("Hello World")
print("Hello\nWorld")


#FINDING LENGTH
text = "Python Programming"
print(len(text))


#INDEXING
word = "Python"
print(word[0])
print(word[1])
print(word[2])

#NEGATIVE INDEXING
print(word[-1])
print(word[-2])


#SLICING
text = "Python Programming"
print(text[0:6])
print(text[7:])
print(text[:])

#NEGATIVE SLICING
print(text[-5:])


#STEP SIZE
print(text[::1])
print(text[::2])
print(text[::3])

#REVERSE STRING
print(text[::-1])


#IMMUTABILITY
word = "Hello"
#word[0] = "C"  #GIVES AN ERROR
word = "Cello"
print(word)


#CONCATENATION (JOINING STRINGS)
first = "Athul"
last = "Babu"
print(first + " " + last)


#STRING REPETITION
word = "Python "
print(word * 3)

#CONVERTING A NUMBER INTO A STRING
number = 30
print("My age is " + str(number))
