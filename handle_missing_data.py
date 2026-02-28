import pandas as pd
import numpy as np


file_path = "C:/Users/divya/OneDrive/Documents/car_missing_values/people-100.csv"   
df = pd.read_csv(file_path)

print("First 5 rows of original dataset:\n")
print(df.head())


df.columns = [
    "User_Id", 
    "First_Name", 
    "Last_Name", 
    "Sex",
    "Email", 
    "Phone", 
    "Date_of_Birth",
    "Date",
    "Job_Title"
]

print("\nUpdated Column Names:\n")
print(df.columns)

print("\nMissing values per column:\n")
print(df.isnull().sum())

print("\nTotal Missing Values in Dataset:", df.isnull().sum().sum())

missing_percent = (df.isnull().sum() / len(df)) * 100
print("\nMissing Percentage per Column:\n")
print(missing_percent)

df["Sex"].fillna(df["Sex"].mode()[0], inplace=True)


df["Phone"].fillna("Not Available", inplace=True)

df["Job_Title"].fillna("Unknown", inplace=True)


print("\nAfter Handling Missing Values:\n")
print(df.isnull().sum())

df.to_csv("people_100_cleaned.csv", index=False)

print("\nData cleaning completed successfully!")