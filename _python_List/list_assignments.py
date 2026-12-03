#CREATE A LIST OF 5 SUBJECTS AND PRINT THE FIRST SUBJECT
subjects = ["Maths", "Science", "English", "Python", "History"]
print(subjects[0])


#PRINT THE LAST ELEMENT
numbers = [10, 20, 30, 40, 50]
print(numbers[-1])

#ADD A NEW MOBILE BRAND
x = ["Samsung", "Apple", "OnePlus"]
x.append("Vivo")
print(x)

#PRINT TOTAL NUMBER OF STUDENT NAMES
students = ["Athul", "Jithin", "Justin", "Devan", "Abin"]
print(len(students))

#30 TO 35
numbers = [10, 20, 30, 40]
numbers[2] = 35
print(numbers)


#REMOVE MATHS FROM THE LIST
subjects = ["Science", "Maths", "English"]
subjects.remove("Maths")
print(subjects)


#PRINT THE MAXIMUM VALUE
numbers = [10, 50, 20, 80, 30]
print(max(numbers))

#PRINT CITY NAMES IN ALPHABETICAL ORDER
cities = ["Kochi", "Delhi", "Mumbai", "Chennai", "Bangalore"]
print(sorted(cities))

#COMBINE TWO LISTS
list1 = [1, 2, 3]
list2 = [4, 5, 6]
list1.extend(list2)
print(list1)

#CHECK WHETHER PEN EXISTS
items = ["book", "pen", "pencil"]
print("pen" in items)
