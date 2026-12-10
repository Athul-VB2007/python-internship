#CREATE A DICTIONARY WITH KEYS NAME AND AGE AND PRINT THE VALUES
d = {"name": "Athul", "age": 20}
print(d.values())

#CREATE A DICTIONARY OF STUDENT DETAILS AND PRINT THE STUDENT NAME
d = {"name": "Athul", "age": 20, "course": "BCA"}
print(d["name"])

#CREATE A DICTIONARY OF 3 SUBJECTS AND MARKS AND PRINT ALL THE KEYS
d = {"Maths": 90, "English": 85, "Science": 95}
print(d.keys())

#ADD A NEW KEY CITY TO A DICTIONARY
d = {"name": "Athul", "age": 20}
d["city"] = "Kerala"
print(d)

#CHANGE THE VALUE OF B TO 50
d = {"a": 10, "b": 20}
d["b"] = 50
print(d)

#REMOVE THE KEY AGE FROM A DICTIONARY
d = {"name": "Athul", "age": 20}
d.pop("age")
print(d)

#CREATE A DICTIONARY OF EMPLOYEE DETAILS AND PRINT ALL VALUES
d = {"name": "Arun", "salary": 25000, "age": 25}
print(d.values())

#CHECK WHETHER THE KEY SALARY EXISTS IN A DICTIONARY
d = {"name": "Arun", "age": 25, "salary": 25000}
print("salary" in d)

#CREATE TWO DICTIONARIES AND COMBINE THEM INTO ONE
d1 = {"name": "Athul"}
d2 = {"age": 20}
d1.update(d2)
print(d1)

#PRINT THE TOTAL NUMBER OF KEY-VALUE PAIRS IN A DICTIONARY
d = {"name": "Athul", "age": 20, "city": "Kerala"}
print(len(d))