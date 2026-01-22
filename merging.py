import pandas as pd
import numpy as np

# --- TABLE 1: Sales Data (From our previous task) ---
sales_data = {
    'Transaction_ID': [101, 102, 103, 104, 105, 106, 107, 108],
    'Customer': ['Alex', 'Sam', 'Jordan', 'Alex', 'Taylor', 'Sam', 'Jordan', 'Alex'],
    'Price': [60, 350, 60, 1200, 70, 400, 1200, 60],
    'Quantity': [1, 1, 2, 1, 1, 2, 1, 3]
}
df_sales = pd.DataFrame(sales_data)
df_sales['Total_Spent'] = df_sales['Price'] * df_sales['Quantity']

shipping_data = {
    'Client_Name': ['Alex', 'Sam', 'Jordan'],
    'Address': ['123 North St', '456 South Rd', '789 West Ave']
}
df_shipping = pd.DataFrame(shipping_data)

# This joins the tables where the 'Customer' name matches
merged_df = pd.merge(df_sales, df_shipping, left_on='Customer', right_on='Client_Name')

print(merged_df)

audit_df = pd.merge(df_sales, df_shipping, left_on='Customer', right_on='Client_Name' ,how='outer')

# find sales with no address
no_address = audit_df[audit_df['Address'].isnull() & audit_df['Transaction_ID'].notnull()]


# find clients with no transaction
no_sales = audit_df[audit_df['Transaction_ID'].isnull()]

print("Shipping Errors (No Address):")
print(no_address['Customer'])


print("\nPotential Leads (No Purchases):")
print(no_sales['Client_Name'])

jan_sales = pd.DataFrame({'Item': ['A', 'B'], 'Price': [10, 20]})
feb_sales = pd.DataFrame({'Item': ['C', 'D'], 'Price': [30, 40]})

# Stack them vertically
all_sales = pd.concat([jan_sales, feb_sales], ignore_index=True)

print(all_sales)