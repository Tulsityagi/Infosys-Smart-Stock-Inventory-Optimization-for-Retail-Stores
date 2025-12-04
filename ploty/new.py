import pandas as pd
import plotly.express as px


file_path = r"C:\Users\User\OneDrive\Desktop\Infosys Internship Project\updated_dataset.csv"
df = pd.read_csv(file_path)

print(" Dataset Loaded Successfully")


selected_product = "Rice"  

product_df = df[df["Product_Name"] == selected_product]
month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
product_df["Month"] = pd.Categorical(
    product_df["Month"],
    categories=month_order,
    ordered=True
)

product_df = product_df.sort_values("Month")
fig = px.line(
    product_df,
    x="Month",
    y="Units_Sold",
    title=f"Monthly Sales Trend of {selected_product} (Units Sold)",
    markers=True
)

fig.show()
