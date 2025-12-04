import pandas as pd
file_path=r'C:\Users\User\OneDrive\Desktop\Infosys Internship Project\sales_data.csv'
df=pd.read_csv(file_path)
df=df.dropna(subset=['Product_ID'])
df['Total_sales']=df['Units_Sold']*df["Price"]
df.to_csv("updated_dataset.csv", index=False)