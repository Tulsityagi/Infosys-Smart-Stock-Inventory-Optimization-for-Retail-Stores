import pandas as pd
data={
    'Iten_ID':[101,102,103,104],
    'Item_name':['watch','laptop','mobile','mouse'],
    'Quantity':[50,79,53,709],
    'sales':[67,69,78,59]
}
df=pd.DataFrame(data)
print(df)




import pandas as pd
df = pd.DataFrame({
    'Name': ['Tulsi', 'Bhavya', 'Toshit', 'Shivani', 'Bhavya'],
    'Product': ['Soap', 'Chocolates', 'Books', 'Pens', 'Laptops'],
    'Sales': [3000, 5000, 4500, 1000, 500]
})
print(df['Sales'].agg(['min', 'max', 'mean', 'sum', 'median', 'std']))


import pandas as pd
students = ['Amit', 'Riya', 'Neha', 'Sohan', 'Priya']
index_values = [5, 7, 9, 11, 13]
student_series = pd.Series(students, index=index_values)
print("Pandas Series of Student Names:")
print(student_series)
