#ADD ELEMENT
x = {10, 20}
x.add(30)
print(x)

#ADD MULTIPLE ELEMENTS
x = {10, 20}
x.update([30, 40])
print(x)


#REMOVE ELEMENT
x = {10, 20, 30}
x.remove(20)
print(x)

#DISCARD ELEMENT
x = {10, 20, 30}
x.discard(20)
print(x)


#UNION OF TWO SETS
x = {1, 2, 3}
z = {3, 4, 5}
print(x.union(z))


#COMMON ELEMENTS
x = {1, 2, 3}
z = {2, 3, 4}
print(x.intersection(z))


#SET DIFFERENCE
x = {1, 2, 3}
z = {2, 3, 4}
print(x.difference(z))


#SYMMETRIC DIFFERENCE
x = {1, 2, 3}
z = {2, 3, 4}
print(x.symmetric_difference(z))


#CLEAR SET
x = {10, 20, 30}
x.clear()
print(x)

