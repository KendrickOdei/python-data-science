import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_excel("bank_transactions.xlsx")

plt.figure(figsize=(8, 5))  # Set figure size
sns.barplot(x=df["Customer_ID"], y=df["Amount"], palette="viridis")  
plt.title("Total Transaction Amount Per Customer")
plt.xlabel("Customer ID")
plt.ylabel("Transaction Amount")
plt.xticks(rotation=45)  # Rotate labels for readability
plt.show()

