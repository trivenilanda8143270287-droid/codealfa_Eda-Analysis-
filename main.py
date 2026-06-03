import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_excel("eda results.xlsx")

# Show first 5 rows
print("\nFIRST 5 ROWS")
print(df.head())

# Dataset Shape
print("\nDATASET SHAPE")
print(df.shape)

# Column Names
print("\nCOLUMN NAMES")
print(df.columns)


#  Dataset Information
print("\nDATASET INFO")
print(df.info())

# Missing Values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Statistical Summary

print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Duplicate Rows
print("\nDUPLICATE ROWS")
print(df.duplicated().sum())

# Histogram
df.hist(figsize=(10,8))
plt.show()
df.hist()

# Correlation Heatmap
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.show()

# Highest sgpa
top_student = df.loc[df['SGPA'].idxmax()]

print("\nHIGHEST SGPA")
print(top_student['SGPA'])

print("\nTOP STUDENT")
print(top_student['STUDENT NAME'])

print("\nSTUDENT NAME AND SGPA AND Reg.No")
low_sgpa = df[df['SGPA'] < 7.9]
print(low_sgpa[['STUDENT NAME','Reg.No','SGPA']])

print(df.loc[df['SGPA'].idxmin()][['STUDENT NAME','SGPA','Reg.No']])