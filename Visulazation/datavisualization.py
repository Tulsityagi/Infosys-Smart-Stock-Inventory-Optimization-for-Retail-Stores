import pandas as pd
import matplotlib.pyplot as plt

file_path = r"C:\Users\User\OneDrive\Desktop\Infosys Internship Project\updated_dataset.csv"
df = pd.read_csv(file_path)

print(" Dataset Loaded Successfully!")
print(df.head())
plt.figure()
plt.hist(df['Price'], bins=10, edgecolor='black')
plt.title('Distribution of Price')
plt.xlabel('Price')
plt.ylabel('Frequency')
plt.show()

product_name = "Rice"   
product_data = df[df['Product_Name'] == product_name]

plt.figure()
plt.plot(product_data['Month'], product_data['Total_sales'], marker='o')
plt.title(f"Monthly Sales Trend - {product_name}")
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.show()

sales_by_product = df.groupby('Product_Name')['Total_sales'].sum()

plt.figure()
sales_by_product.plot(kind='bar', edgecolor='black')
plt.title("Total Sales by Product")
plt.xlabel("Product Name")
plt.ylabel("Total Sales")
plt.show()

plt.figure()
plt.scatter(df['Units_Sold'], df['Total_sales'])
plt.title("Units Sold vs Total Sales")
plt.xlabel("Units Sold")
plt.ylabel("Total Sales")
plt.show()

avg_stock = df.groupby('Product_Name')['Opening_Stock'].mean()

plt.figure()
avg_stock.plot(kind='bar', edgecolor='black')
plt.title("Average Opening Stock by Product")
plt.xlabel("Product Name")
plt.ylabel("Opening Stock")
plt.show()
