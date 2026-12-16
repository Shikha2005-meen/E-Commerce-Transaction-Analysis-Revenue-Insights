
import pandas as pd

# Load cleaned data
df = pd.read_csv("cleaned_sales.csv", parse_dates=["InvoiceDate"])

# Revenue calculation
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Date-based features
df["Year"] = df["InvoiceDate"].dt.year
df["Month"] = df["InvoiceDate"].dt.month
df["MonthName"] = df["InvoiceDate"].dt.month_name()
df["DayOfWeek"] = df["InvoiceDate"].dt.day_name()
df["InvoiceHour"] = df["InvoiceDate"].dt.hour

# Total revenue per invoice
df["OrderRevenue"] = df.groupby("InvoiceNo")["Revenue"].transform("sum")

# Save transformed dataset
df.to_csv("data/processed/enriched_sales.csv", index=False)

# Check results
print("Final Shape:", df.shape)
print(df.head())
print("\nFeature Engineering Completed!")
