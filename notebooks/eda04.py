
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load transformed data
df = pd.read_csv("data/processed/enriched_sales.csv")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# 1. Overall Business Performance
print("\n--- Overall Performance ---")
print("Total Revenue:", df["Revenue"].sum())
print("Total Orders:", df["InvoiceNo"].nunique())
print("Total Customers:", df["CustomerID"].nunique())
print("Total Products:", df["StockCode"].nunique())

# 2. Country-wise Revenue
country = df.groupby("Country")["Revenue"].sum().sort_values(ascending=False)
print("\n--- Top 10 Countries ---")
print(country.head(10))

# 3. Product-wise Revenue
products = df.groupby("Description")["Revenue"].sum().sort_values(ascending=False)
print("\n--- Top 10 Products ---")
print(products.head(10))

# 4. Monthly Revenue
df["YearMonth"] = df["InvoiceDate"].dt.to_period("M").astype(str)
monthly = df.groupby("YearMonth")["Revenue"].sum()
print("\n--- Monthly Revenue ---")
print(monthly)

# 5. Top 10 Customers
customers = df.dropna(subset=["CustomerID"])
top_customers = customers.groupby("CustomerID")["Revenue"].sum().sort_values(ascending=False)
print("\n--- Top 10 Customers ---")
print(top_customers.head(10))

# 6. Visualizations
plt.figure(figsize=(10, 5))
country.head(10).plot(kind="bar")
plt.title("Top 10 Countries by Revenue")
plt.ylabel("Revenue (£)")
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 5))
monthly.plot(kind="line", marker="o")
plt.title("Monthly Revenue Trend")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 5))
products.head(10).plot(kind="bar")
plt.title("Top 10 Products by Revenue")
plt.ylabel("Revenue (£)")
plt.tight_layout()
plt.show()

print("\nEDA Completed Successfully!")




