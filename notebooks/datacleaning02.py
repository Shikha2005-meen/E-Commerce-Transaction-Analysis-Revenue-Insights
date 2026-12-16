
import pandas as pd

# Load sampled dataset
df_sample = pd.read_csv(
    "C:\\Users\\shikha\\OneDrive\\Desktop\\E-Commerce-Transaction-Analysis\\data\\processed\\online_retail_10_percent.csv"
)


# DATA CLEANING

# 1. Create a copy
df_clean = df_sample.copy()

# 2. Remove exact duplicates
df_clean = df_clean.drop_duplicates()

# 3. Handle missing descriptions
df_clean["Description"] = df_clean["Description"].fillna("Unknown Product")

# 4. Standardize text
df_clean["Description"] = df_clean["Description"].str.strip()
df_clean["Country"] = df_clean["Country"].str.strip()
df_clean["StockCode"] = df_clean["StockCode"].astype(str).str.strip()

# 5. Correct data types
df_clean["InvoiceNo"] = df_clean["InvoiceNo"].astype(str)
df_clean["InvoiceDate"] = pd.to_datetime(df_clean["InvoiceDate"])
df_clean["CustomerID"] = df_clean["CustomerID"].astype("Int64")

# 6. Separate cancelled transactions
cancelled_data = df_clean[
    df_clean["InvoiceNo"].str.startswith("C")
].copy()

df_clean = df_clean[
    ~df_clean["InvoiceNo"].str.startswith("C")
].copy()

# 7. Separate returned products
returns_data = df_clean[df_clean["Quantity"] < 0].copy()
df_clean = df_clean[df_clean["Quantity"] > 0].copy()

# 8. Separate free items
free_items = df_clean[df_clean["UnitPrice"] == 0].copy()

# 9. Keep valid sales records
df_clean = df_clean[df_clean["UnitPrice"] > 0].copy()

# 10. Calculate revenue
df_clean["Revenue"] = df_clean["Quantity"] * df_clean["UnitPrice"]

# 11. Save cleaned datasets
df_clean.to_csv("cleaned_sales.csv", index=False)
returns_data.to_csv("returns_data.csv", index=False)
cancelled_data.to_csv("cancelled_data.csv", index=False)
free_items.to_csv("free_items.csv", index=False)

# 12. Final results
print("\n========== CLEANING RESULTS ==========")
print("Clean Sales:", df_clean.shape)
print("Returns:", returns_data.shape)
print("Cancelled:", cancelled_data.shape)
print("Free Items:", free_items.shape)

print("\nRemaining Missing Values:")
print(df_clean.isnull().sum())

print("\nRemaining Duplicates:", df_clean.duplicated().sum())
print("\nCleaning Completed Successfully!")
