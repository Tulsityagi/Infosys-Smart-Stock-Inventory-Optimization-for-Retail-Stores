import pandas as pd
import numpy as np
file_path = r"C:\Users\User\OneDrive\Desktop\Infosys Internship Project\sales_data.csv"
df = pd.read_csv(file_path)
print("Original Data:")
print(df)

print("\n Null Values Count:")
print(df.isnull().sum())
df = df.dropna(how="all")
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].mean())
df["Price"] = df["Price"].fillna(df["Price"].mean())
df["Opening_Stock"] = df["Opening_Stock"].fillna(df["Opening_Stock"].mean())

df["Product_ID"] = df["Product_ID"].fillna(df["Product_ID"].mode()[0])
df["Product_Name"] = df["Product_Name"].fillna(df["Product_Name"].mode()[0])
df["Month"] = df["Month"].fillna(df["Month"].mode()[0])

print("\n✅ Cleaned Data (After Null Handling):")
print(df)


