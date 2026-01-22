import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns



electronics = pd.DataFrame({
    
    'Transaction_ID': [101, 102, 103, 104, 105, 106, 107, 108],
    'Customer': ['Alex', 'Sam', 'Jordan', 'Alex', 'Taylor', 'Sam', 'Jordan', 'Alex'],
    'Category': ['Video Games', 'Home Appliances', 'Video Games', 'Computers', 'Video Games', 'Home Appliances', 'Computers', 'Video Games'],
    'Price': [60, 350, 60, 1200, 70, 400, np.nan, 60],
    'Quantity': [1, 1, 2, 1, 1, 2, 1, 3],
    'Sale_Date' : ['2023-05-01', '2023-05-02', '2023-05-02', '2023-05-03', '2023-05-04', '2023-05-04', '2023-05-06', '2023-05-05']

})

electronics['Price'] = electronics['Price'].fillna(1200)

electronics['Total_Spent'] = electronics['Price'] * electronics['Quantity']

electronics['Day_Name'] = pd.to_datetime(electronics['Sale_Date']).dt.day_name()

daily_revenue = electronics.groupby('Day_Name')['Total_Spent'].sum()

print(electronics)

print(daily_revenue.sort_values(ascending=False))

sns.set_theme(style="whitegrid")

# Creates a bar plot directly from the DataFrame
plt.figure(figsize=(10, 6))
sns.barplot(data=electronics, x='Category', y='Total_Spent', estimator=sum, palette='rocket')

plt.title('Revenue Analysis with Seaborn')
plt.show()


# plt.figure(figsize=(10,6))
# plt.bar(daily_revenue.index, daily_revenue.values, color='skyblue')

# plt.title('Total Revenue by Day of the Week')
# plt.xlabel('Day')
# plt.ylabel('Revenue ($)')

# # Show the plot
# plt.show()

# electronics['Sale_Date'] = pd.to_datetime(electronics['Sale_Date']).dt.date

# electronics['Is_Weekend'] = pd.to_datetime(electronics['Sale_Date']).dt.day_name().isin(['Saturday', 'Sunday'])


# print(electronics[['Sale_Date', 'Is_Weekend']])


# new_arrivals = pd.DataFrame({
#     'products': ['Webcam', 'Microphone'],
#     'Price': [120, 400],
#     'Quantity': [21, 18]
# })


# new_arrivals = new_arrivals.rename(columns={'products': 'Category'})

# #  Add a 'Customer' column with a placeholder
# new_arrivals['Customer'] = 'Inventory_Update'

# #  Now concat
# clean_combined = pd.concat([electronics, new_arrivals], ignore_index=True)

# print(clean_combined.tail())

