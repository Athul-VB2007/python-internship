#CREATING A LIST
fruits = ["apple", "banana", "mango"]
print(fruits)
print(type(fruits))


#DIFFERENT DATA TYPES
x = ["Athul", 20, 5.8, True]
print(x)

#LENGTH OF A LIST
numbers = [10, 20, 30,]
print(len(numbers))

#INDEXING
fruits = ["apple", "banana", "mango"]
print(fruits[0])
print(fruits[1])
print(fruits[-1])

#SLICING
numbers = [10, 20, 30, 40, 50]
print(numbers[1:4])
print(numbers[2:])
print(numbers[:])


#CHANGING LIST ELEMENTS
fruits = ["apple", "banana", "mango"]
fruits[1] = "orange"
print(fruits)

#JOINING LISTS
list1 = [1, 2, 3]
list2 = [4, 5, 6]
print(list1 + list2)

#REPEATING A LIST
numbers = [1, 2, 3]
print(numbers * 3)

#CHECKING ELEMENTS
fruits = ["apple", "banana",]
print("apple" in fruits)
print("grapes" not in fruits)


#NESTED LISTS
list1 = [1, 2, 3]
list2 = [4, 5, 6]
x = [list1, list2]
print(x)
print(x[0])
print(x[0][1])
