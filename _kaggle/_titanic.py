
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# LOAD DATASET
folder = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(folder, 'titanic.csv'))

# DISPLAY DATASET
print(df)

# CHECK DATASET SHAPE
print(df.shape)

# DISPLAY FIRST 10 ROWS
print(df.head(10))

# DISPLAY LAST 17 ROWS
print(df.tail(17))

# CHECK DATASET INFORMATION
df.info()

# STATISTICAL SUMMARY
print(df.describe())

# CHECK DUPLICATE VALUES
print(df.duplicated().value_counts())

# CHECK MISSING VALUES
print(df.isnull().sum())

# CHECK MISSING VALUE PERCENTAGE
print((df.isnull().sum() / len(df)) * 100)

# VISUALIZE MISSING VALUES
missing = df.isnull().sum()

ax = missing.plot(kind='bar', color='skyblue')
plt.title('Missing Values per Column')
plt.ylabel('Count of Missing Values')
plt.xlabel('Column')
plt.xticks(rotation=45)

# ADD VALUE LABELS
for index, value in enumerate(missing):
    plt.text(index, value + 5, str(value), ha='center', va='bottom', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.show()

# DROP CABIN COLUMN
df = df.drop(columns=['Cabin'])

# FILL AGE WITH MEDIAN
df['Age'] = df['Age'].fillna(df['Age'].median())

# FILL EMBARKED WITH MODE
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

# CHECK MISSING VALUES AGAIN
print(df.isnull().sum())

# 1. SURVIVAL COUNT
survival_counts = df['Survived'].value_counts()

print("Survival Counts:\n", survival_counts)

sns.countplot(x='Survived', data=df)
plt.title('Survival Count (0 = Died, 1 = Survived)')
plt.xlabel('Survived')
plt.ylabel('Passenger Count')
plt.show()

# 2. SURVIVAL BY GENDER
gender_counts = df['Sex'].value_counts()

print("\nGender Counts:\n", gender_counts)

survival_by_gender = df.groupby(['Sex', 'Survived']).size()

print("\nSurvival by Gender:\n", survival_by_gender)

sns.countplot(x='Sex', hue='Survived', data=df)
plt.title('Survival by Gender')
plt.xlabel('Gender')
plt.ylabel('Passenger Count')
plt.legend(title='Survived')
plt.show()

# 3. PASSENGER CLASS DISTRIBUTION
pclass_counts = df['Pclass'].value_counts().sort_index()

print("\nPassenger Class Counts:\n", pclass_counts)

labels = ['Class 1 (Upper)', 'Class 2 (Middle)', 'Class 3 (Lower)']

plt.figure(figsize=(7, 7))
plt.pie(pclass_counts, labels=labels, autopct='%1.1f%%', startangle=140)
plt.title('Passenger Class Distribution (Pclass)')
plt.axis('equal')
plt.show()

# 4. AGE DISTRIBUTION
sns.kdeplot(df['Age'], fill=True, color='skyblue')
plt.title('Age Distribution (KDE Plot)')
plt.xlabel('Age')
plt.ylabel('Density')
plt.show()

# 5. AGE VS SURVIVAL
sns.histplot(data=df, x='Age', hue='Survived', multiple='stack', bins=20)
plt.title('Age Distribution by Survival Status')
plt.xlabel('Age')
plt.ylabel('Count')
plt.show()

# 6. SURVIVAL BY AGE GROUP
df['AgeGroup'] = pd.cut(df['Age'], bins=[0, 12, 18, 40, 60, 100], labels=['Child', 'Teen', 'Adult', 'Middle Age', 'Senior'])

sns.countplot(x='AgeGroup', hue='Survived', data=df)
plt.title('Survival by Age Group')
plt.show()
