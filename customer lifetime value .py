import pandas as pd
import matplotlib.pyplot as plt

print("Customer Lifetime Value Estimation")

# File path (same folder)
file_path = "customer_lifetime_value.csv"

df = pd.read_csv(file_path)

print("\nDataset Preview:")
print(df.head())

# Column names from your CSV
customer_id = "customer_id"
purchase_history = "purchase_history"
tenure = "tenure"
total_spent = "total_spent"

# Convert to numeric
df[purchase_history] = pd.to_numeric(df[purchase_history], errors='coerce')
df[tenure] = pd.to_numeric(df[tenure], errors='coerce')
df[total_spent] = pd.to_numeric(df[total_spent], errors='coerce')
df["CLV"] = pd.to_numeric(df["CLV"], errors='coerce')

# Remove null values
df = df.dropna()

# Average CLV
print("\nAverage CLV:", df["CLV"].mean())

# 1️⃣ Histogram
plt.figure()
plt.hist(df["CLV"], bins=20)
plt.title("CLV Distribution")
plt.xlabel("CLV")
plt.ylabel("Frequency")
plt.show()

# 2️⃣ Top 5 Customers
top_customers = df.sort_values(by="CLV", ascending=False).head(5)

plt.figure()
plt.bar(top_customers[customer_id].astype(str), top_customers["CLV"])
plt.title("Top 5 Customers by CLV")
plt.xticks(rotation=45)
plt.show()

# 3️⃣ Scatter Plot
plt.figure()
plt.scatter(df[total_spent], df["CLV"])
plt.xlabel("Total Spent")
plt.ylabel("CLV")
plt.title("Total Spent vs CLV")
plt.show()