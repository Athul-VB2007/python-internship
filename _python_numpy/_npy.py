
#TASK 1-24: NUMPY BASIC PROGRAMS.

import numpy as np

#TASK 1: CREATE A 1D ARRAY FROM 1 TO 10.
a = np.arange(1, 11)
print(a)

#TASK 2: CREATE AN ARRAY OF ZEROS.
a = np.zeros(5)
print(a)

#TASK 3: CREATE A 4X4 ARRAY OF ONES.
a = np.ones((4, 4))
print(a)

#TASK 4: CREATE AN ARRAY OF EVEN NUMBERS.
a = np.arange(2, 21, 2)
print(a)

#TASK 5: CREATE AN ARRAY WITH STEP 5.
a = np.arange(10, 51, 5)
print(a)

#TASK 6: MULTIPLY ARRAY ELEMENTS BY 3.
a = np.array([1, 2, 3])
print(a * 3)

#TASK 7: ADD TWO ARRAYS.
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(a + b)

#TASK 8: FIND THE MEAN OF AN ARRAY.
a = np.array([10, 20, 30, 40])
print(np.mean(a))

#TASK 9: FIND THE SQUARE ROOT OF ARRAY ELEMENTS.
a = np.array([4, 9, 16, 25])
print(np.sqrt(a))

#TASK 10: CREATE A RANDOM ARRAY AND FIND ITS SUM.
a = np.random.rand(5)
print(a)
print(np.sum(a))

#TASK 11: SLICE THE FIRST 5 ELEMENTS.
a = np.arange(1, 11)
print(a[:5])

#TASK 12: GET THE LAST TWO ELEMENTS.
a = np.array([10, 20, 30, 40, 50])
print(a[-2:])

#TASK 13: CHANGE THE 3RD ELEMENT TO 99.
a = np.array([1, 2, 3, 4, 5])
a[2] = 99
print(a)

#TASK 14: ACCESS AN ELEMENT IN A MATRIX.
a = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])
print(a[1, 2])

#TASK 15: REVERSE AN ARRAY USING SLICING.
a = np.array([1, 2, 3, 4, 5])
print(a[::-1])

#TASK 16: GENERATE A RANDOM INTEGER.
a = np.random.randint(1, 101)
print(a)

#TASK 17: GENERATE A RANDOM 3X3 ARRAY.
a = np.random.rand(3, 3)
print(a)

#TASK 18: GENERATE RANDOM NUMBERS FROM NORMAL DISTRIBUTION.
a = np.random.randn(5)
print(a)

#TASK 19: GENERATE 10 RANDOM NUMBERS.
a = np.random.rand(10)
print(a)

#TASK 20: SHUFFLE AN ARRAY RANDOMLY.
a = np.array([1, 2, 3, 4, 5])
np.random.shuffle(a)
print(a)

#TASK 21: TRANSPOSE A MATRIX.
a = np.array([[1, 2, 3],
              [4, 5, 6]])
print(a.T)

#TASK 22: RESHAPE AN ARRAY INTO 3X4.
a = np.arange(1, 13)
b = a.reshape(3, 4)
print(b)

#TASK 23: RESIZE AN ARRAY INTO 3X3.
a = np.array([1, 2, 3, 4, 5])
b = np.resize(a, (3, 3))
print(b)

#TASK 24: CONVERT A 2D ARRAY INTO 1D.
a = np.array([[1, 2, 3],
              [4, 5, 6]])
b = a.flatten()
print(b)
