
#IMPORTING REQUIRED LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

#LOADING THE DATASET

folder = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(folder, "gender_classification.csv"))

print(df)

#DISPLAYING FIRST 5 ROWS

print(df.head())

#DISPLAYING DATASET INFORMATION

df.info()

#DISPLAYING DATASET SHAPE

print(df.shape)

#DISPLAYING COLUMN NAMES

print(df.columns)

#CHECKING MISSING VALUES

print("Missing values:\n", df.isnull().sum())

#CHECKING DUPLICATE ROWS

print("Duplicate rows:", df.duplicated().sum())

#REMOVING DUPLICATE ROWS

df = df.drop_duplicates()

#RECHECKING DUPLICATE VALUES

print("Duplicate rows:", df.duplicated().sum())

#ENCODING GENDER VALUES

le = LabelEncoder()

df["gender"] = le.fit_transform(df["gender"])

print(df.head())

#SEPARATING INPUT AND OUTPUT DATA

X = df.drop("gender", axis=1)
y = df["gender"]

print(X)
print(y)

#SPLITTING DATASET INTO TRAINING AND TESTING DATA

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)

#CREATING LOGISTIC REGRESSION MODEL

log_reg = LogisticRegression(max_iter=1000)

#TRAINING THE MODEL

log_reg.fit(X_train, y_train)

#PREDICTING TEST DATA

y_pred_log = log_reg.predict(X_test)

print(y_pred_log)

#CHECKING MODEL ACCURACY

print("Logistic Regression Results")

print("Accuracy:", accuracy_score(y_test, y_pred_log))

print(classification_report(
    y_test,
    y_pred_log,
    target_names=le.classes_
))

#GENERATING CONFUSION MATRIX

cm = confusion_matrix(y_test, y_pred_log)

#DISPLAYING CONFUSION MATRIX

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=le.classes_
)

disp.plot()

plt.title("Confusion Matrix - Logistic Regression")
plt.show()

#EXTERNAL PREDICTION

new_data = [[0, 13.5, 6.2, 1, 1, 0, 1]]

#CONVERTING INPUT INTO DATAFRAME

new_data_df = pd.DataFrame(new_data, columns=X.columns)

#PREDICTING RESULT

log_result = log_reg.predict(new_data_df)[0]

print("Logistic Regression:", le.inverse_transform([log_result])[0])
