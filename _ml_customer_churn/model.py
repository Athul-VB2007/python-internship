
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

#LOAD DATASET
df = pd.read_csv("telco_churn.csv")

print(df.head())
print(df.isnull().sum())

#DATA PREPROCESSING
df = df.drop("customerID", axis=1)
df = df.drop("tenure", axis=1)

df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df = df.dropna()

df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})

df = pd.get_dummies(df)

#SEPARATE INPUT AND OUTPUT
x = df.drop("Churn", axis=1)
y = df["Churn"]

#SPLIT DATASET
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)

#LOGISTIC REGRESSION
model1 = LogisticRegression(max_iter=1000)
model1.fit(x_train, y_train)
pred1 = model1.predict(x_test)

#RANDOM FOREST
model2 = RandomForestClassifier(n_estimators=100, random_state=42)
model2.fit(x_train, y_train)
pred2 = model2.predict(x_test)

#MODEL EVALUATION
acc1 = accuracy_score(y_test, pred1)
acc2 = accuracy_score(y_test, pred2)

print("LOGISTIC REGRESSION ACCURACY:", acc1)
print("RANDOM FOREST ACCURACY:", acc2)

print("LOGISTIC REGRESSION REPORT")
print(classification_report(y_test, pred1))

print("RANDOM FOREST REPORT")
print(classification_report(y_test, pred2))

#SELECT BEST MODEL
if acc1 > acc2:
    model = model1
    print("BEST MODEL: LOGISTIC REGRESSION")
else:
    model = model2
    print("BEST MODEL: RANDOM FOREST")

#SAVE MODEL
joblib.dump(model, "churn_model.pkl")
joblib.dump(x.columns.tolist(), "columns.pkl")

#GRAPH 1
original = pd.read_csv("telco_churn.csv")

sns.countplot(x="Churn", data=original)
plt.title("Customer Churn Count")
plt.show()

#GRAPH 2
sns.histplot(data=original, x="MonthlyCharges", hue="Churn")
plt.title("Monthly Charges and Churn")
plt.show()

print("MODEL SAVED SUCCESSFULLY")

