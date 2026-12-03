#LEN()
numbers = [10, 20, 30, 40]
print(len(numbers))

#MIN() AND MAX()
numbers = [10, 50, 20,]
print(min(numbers))
print(max(numbers))

#SUM()
numbers = [10, 20, 30]
print(sum(numbers))


#SORTED()
numbers = [5, 2, 8, 1, 3]
print(sorted(numbers))
print(sorted(numbers, reverse=True))


#APPEND()
x = ["apple", "banana"]
x.append("mango")
print(x)


#EXTEND()
x = ["apple", "banana"]
add = ["mango", "orange"]
x.extend(add)
print(x)


#INSERT()
x = ["apple", "banana"]
x.insert(1, "mango")
print(x)


#POP()
x = ["apple", "banana", "mango"]
x.pop()
print(x)

#REMOVE()
x = ["apple", "banana", "mango"]
x.remove("banana")
print(x)

#COUNT()
numbers = [1, 2, 2, 3, 2, 4]
print(numbers.count(2))

#INDEX()
x = ["apple", "banana", "mango"]
print(x.index("banana"))

#SORT()
numbers = [5, 2, 8, 1, 3]
numbers.sort()
print(numbers)
numbers.sort(reverse=True)
print(numbers)

#REVERSE()
numbers = [1, 2, 3, 4, 5]
numbers.reverse()
print(numbers)
