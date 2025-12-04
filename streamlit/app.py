import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="SmartStock Inventory Optimization", layout="wide")
st.title("📈 SmartStock Inventory Optimization for Retail Stores")

file_path = r"C:\Users\User\OneDrive\Desktop\Infosys Internship Project\updated_dataset.csv"
df = pd.read_csv(file_path)

st.success("✅ Dataset Loaded Successfully!")
st.subheader("📊 Dataset")
st.dataframe(df)


st.subheader("📦 Inventory Optimization Analysis")
df["Remaining_Stock"] = df["Opening_Stock"] - df["Units_Sold"]
reorder_level = 50
df["Reorder_Status"] = np.where(
    df["Remaining_Stock"] < reorder_level,
    "REORDER",
    "SUFFICIENT"
)

st.dataframe(
    df[["Product_Name", "Month", "Opening_Stock", "Units_Sold", "Remaining_Stock", "Reorder_Status"]]
)


st.subheader("📉 Monthly Sales Trend")

selected_product = st.selectbox("Select Product", df["Product_Name"].unique())

product_data = df[df["Product_Name"] == selected_product]

fig, ax = plt.subplots()
ax.plot(product_data["Month"], product_data["Total_sales"])
ax.set_title(f"Sales Trend for {selected_product}")
ax.set_xlabel("Month")
ax.set_ylabel("Total Sales")
st.pyplot(fig)


st.subheader("🔥 Top Selling Products")

top_products = df.groupby("Product_Name")["Units_Sold"].sum().sort_values(ascending=False)
st.bar_chart(top_products)

st.subheader("💰 Profit Analysis")

df["Profit"] = df["Total_sales"] - (df["Units_Sold"] * df["Price"] * 0.7)
profit_chart = df.groupby("Product_Name")["Profit"].sum()
st.bar_chart(profit_chart)


st.subheader("📌 SmartStock Final Insights")

low_stock = df[df["Reorder_Status"] == "REORDER"]

st.warning("⚠ Products That Need Reordering:")
st.dataframe(low_stock[["Product_Name", "Month", "Remaining_Stock"]])

st.success("✅ Inventory Optimization Analysis Completed Successfully!")
