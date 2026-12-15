
#TASK 1: CREATE A DATAFRAME FROM A DICTIONARY CONTAINING NAME AND AGE.
import pandas as pd
import numpy as np

data = {"Name":["Arun","Rahul","Amal"],"Age":[20,21,22]}
df = pd.DataFrame(data)
print(df)

#TASK 2: CREATE A DATAFRAME FROM A LIST OF LISTS.
data = [["Arun",20],["Rahul",21],["Amal",22]]
df = pd.DataFrame(data,columns=["Name","Age"])
print(df)

#TASK 3: CREATE A DATAFRAME FROM A LIST OF TUPLES.
data = [("Arun",20),("Rahul",21),("Amal",22)]
df = pd.DataFrame(data,columns=["Name","Age"])
print(df)

#TASK 4: CREATE A DATAFRAME FROM A NUMPY ARRAY.
data = np.array([[1,2],[3,4],[5,6]])
df = pd.DataFrame(data,columns=["A","B"])
print(df)

#TASK 5: CREATE A DATAFRAME WITH CUSTOM ROW LABELS.
data = {"Name":["Arun","Rahul"],"Age":[20,21]}
df = pd.DataFrame(data,index=["Student 1","Student 2"])
print(df)

#TASK 6: CREATE AN EMPTY DATAFRAME.
df = pd.DataFrame()
print(df)

#TASK 7: CREATE A DATAFRAME WITH ONLY ONE COLUMN NAMED MARKS.
df = pd.DataFrame({"Marks":[80,90,85,95]})
print(df)

#TASK 8: CREATE A DATAFRAME USING TWO PANDAS SERIES.
s1 = pd.Series(["Arun","Rahul","Amal"])
s2 = pd.Series([20,21,22])
df = pd.DataFrame({"Name":s1,"Age":s2})
print(df)

#TASK 9: CREATE A DATAFRAME WITH ID, NAME AND DEPARTMENT.
data = {"ID":[1,2,3],"Name":["Arun","Rahul","Amal"],"Department":["AI","CS","Data Science"]}
df = pd.DataFrame(data)
print(df)

#TASK 10: CREATE A DATAFRAME CONTAINING FIVE STUDENTS AND THEIR MARKS.
data = {"Name":["Arun","Rahul","Amal","Akhil","Vishnu"],"Marks":[80,75,90,85,95]}
df = pd.DataFrame(data)
print(df)

#TASK 11: CREATE A DATAFRAME WITH 10 ROWS AND 4 COLUMNS FILLED WITH ZEROS.
df = pd.DataFrame(np.zeros((10,4)))
print(df)

#TASK 12: CREATE A DATAFRAME WITH 5 ROWS AND 3 COLUMNS FILLED WITH ONES.
df = pd.DataFrame(np.ones((5,3)))
print(df)

#TASK 13: CREATE A DATAFRAME WITH VALUES FROM 1 TO 20 IN 5 ROWS AND 4 COLUMNS.
data = np.arange(1,21).reshape(5,4)
df = pd.DataFrame(data)
print(df)

#TASK 14: CREATE A DATAFRAME WITH INTEGER, STRING, FLOAT AND BOOLEAN DATA TYPES.
data = {"ID":[1,2,3],"Name":["Arun","Rahul","Amal"],"Marks":[85.5,90.5,78.5],"Passed":[True,True,False]}
df = pd.DataFrame(data)
print(df)
