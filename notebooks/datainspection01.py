import pandas as pd
import numpy as np

# Load original dataset
df = pd.read_excel(r"C:\Users\shikha\OneDrive\Desktop\E-Commerce-Transaction-Analysis\data\raw\Online Retail.xlsx")

# Check original dataset
print("Original Shape:", df.shape)

# Take 10% random sample
df_sample = df.sample(frac=0.10, random_state=42)

# Check sampled dataset
print("Sample Shape:", df_sample.shape)

# Display first 5 records
df_sample.head()


df_sample.to_csv(
    r"C:\Users\shikha\OneDrive\Desktop\E-Commerce-Transaction-Analysis\data\processed\online_retail_10_percent.csv",
    index=False
)





# DATA UNDERSTANDING

# 1. Check dataset dimensions
print("\n--- Dataset Shape ---")
print(df_sample.shape)

# 2. Display first 5 records
print("\n--- First 5 Records ---")
print(df_sample.head())

# 3. Display last 5 records
print("\n--- Last 5 Records ---")
print(df_sample.tail())

# 4. Check column names
print("\n--- Column Names ---")
print(df_sample.columns.tolist())

# 5. Check data types and non-null values
print("\n--- Dataset Information ---")
df_sample.info()

# 6. Statistical summary
print("\n--- Statistical Summary ---")
print(df_sample.describe(include="all"))

# 7. Check missing values
print("\n--- Missing Values ---")
print(df_sample.isnull().sum())


print("\n--- Duplicate Records ---")
print(df_sample.duplicated().sum())

print("\n--- Duplicate Invoice Numbers ---")
print(df_sample["InvoiceNo"].duplicated().sum())

print("\n--- Invalid Quantities ---")
print(df_sample[df_sample["Quantity"] <= 0])

print("\n--- Invalid Prices ---")
print(df_sample[df_sample["UnitPrice"] <= 0])

print("\n--- Negative Values ---")
print("Negative Quantity:", (df_sample["Quantity"] < 0).sum())
print("Negative Unit Price:", (df_sample["UnitPrice"] < 0).sum())
