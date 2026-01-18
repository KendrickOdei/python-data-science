import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt



# Simulating a dataset from the store's database
data = {
    'Transaction_ID': [101, 102, 103, 104, 105, 106, 107, 108],
    'Customer': ['Alex', 'Sam', 'Jordan', 'Alex', 'Taylor', 'Sam', 'Jordan', 'Alex'],
    'Category': ['Video Games', 'Home Appliances', 'Video Games', 'Computers', 'Video Games', 'Home Appliances', 'Computers', 'Video Games'],
    'Price': [60, 350, 60, 1200, 70, 400, np.nan, 60],
    'Quantity': [1, 1, 2, 1, 1, 2, 1, 3]
}


df = pd.DataFrame(data)

df['Price'] = df['Price'].fillna(1200)
print(df['Price'])

# total spent

df['Total_Spent'] = df['Price'] * df['Quantity']
print(df['Total_Spent'])

# who spent most money

most_spent = df.groupby('Customer')['Total_Spent'].sum()
print(most_spent)

# highest average transaction

highest_average_txn = df.groupby('Category')['Total_Spent'].mean()
print(highest_average_txn.sort_values(ascending= False))


most_spent.plot(kind='bar', color='skyblue')

plt.title('Total Spending by Customer')
plt.xlabel('Customer Name')
plt.ylabel('Total Dollars ($)')
plt.show()




