import pandas as pd  

# Create a dictionary with sample banking transactions
data = {
    "Transaction_ID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Customer_ID": ["C001", "C002", "C003", "C004", "C005", "C006", "C007", "C008"],
    "Amount": [500.00, -300.00, 200.00, None, 1000.00, -150.00, 750.00, -50.00],
    "Date": ["2024-01-10", "2024-01-11", "2024-01-12", "2024-01-13", 
             "2024-01-14", "2024-01-15", "2024-01-16", "2024-01-17"],
    "Type": ["Credit", "Debit", "Credit", "Debit", "Credit", "Debit", "Credit", "Debit"]
}

# Convert dictionary to DataFrame
df = pd.DataFrame(data)

# Save as Excel file
df.to_excel("bank_transactions.xlsx", index=False)

print("Excel file 'bank_transactions.xlsx' created successfully!")
