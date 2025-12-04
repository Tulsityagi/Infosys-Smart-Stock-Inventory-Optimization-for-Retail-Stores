import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

file_path = r"C:\Users\User\OneDrive\Desktop\Infosys Internship Project\updated_dataset.csv"
df = pd.read_csv(file_path)
print(" Dataset Loaded Successfully!")
print(df.head())

x = df[["Units_Sold"]]     
y = df[["Total_sales"]]   
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.3, random_state=42
)
model = LinearRegression()
model.fit(x_train, y_train)
pred = model.predict(x_test)

print("\n Predicted Sales:\n", pred.flatten())
print("\n Actual Sales:\n", y_test.values.flatten())
new_units = [[120]]   
predicted_sales = model.predict(new_units)

print(f"\n Predicted Sales for 120 Units Sold: ₹{predicted_sales[0][0]:.2f}")
