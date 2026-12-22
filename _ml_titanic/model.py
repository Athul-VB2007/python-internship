
import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# LOAD DATASET
folder = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(folder, 'titanic.csv'))

# CREATE FAMILY SIZE
df['FamilySize'] = df['SibSp'] + df['Parch'] + 1

# SELECT FEATURES
x = df[['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare', 'Embarked', 'FamilySize']]
y = df['Survived']

# SELECT COLUMNS
num = ['Pclass', 'Age', 'SibSp', 'Parch', 'Fare', 'FamilySize']
cat = ['Sex', 'Embarked']

# PREPROCESSING
num_process = Pipeline([
    ('imputer', SimpleImputer(strategy='median'))
])

cat_process = Pipeline([
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('encoder', OneHotEncoder(handle_unknown='ignore'))
])

preprocess = ColumnTransformer([
    ('num', num_process, num),
    ('cat', cat_process, cat)
])

# CREATE MODEL
model = Pipeline([
    ('preprocess', preprocess),
    ('classifier', DecisionTreeClassifier(max_depth=5, random_state=42))
])

# SPLIT DATASET
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42, stratify=y
)

# TRAIN MODEL
model.fit(x_train, y_train)

# PREDICTION
y_pred = model.predict(x_test)

# EVALUATION
print("ACCURACY:", accuracy_score(y_test, y_pred))
print("\nCLASSIFICATION REPORT:\n", classification_report(y_test, y_pred))
print("\nCONFUSION MATRIX:\n", confusion_matrix(y_test, y_pred))

# SAVE MODEL
joblib.dump(model, os.path.join(folder, 'titanic_model.pkl'))

print("\nMODEL SAVED SUCCESSFULLY")
