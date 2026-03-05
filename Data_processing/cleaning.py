import pandas as pd

# STEP 1: Load dataset
df = pd.read_excel("online_retail_raw.xlsx")

print("Original rows:", len(df))

# STEP 2: Inspect missing values
print("Missing values:\n", df.isnull().sum())

# STEP 3: Remove missing CustomerID
df = df.dropna(subset=["CustomerID"])

# STEP 4: Remove returns (negative quantities)
df = df[df["Quantity"] > 0]

# STEP 5: Remove invalid prices
df = df[df["UnitPrice"] > 0]

# STEP 6: Remove exact duplicates
duplicate_rows = df.duplicated().sum()
print("Exact duplicate rows:", duplicate_rows)

df = df.drop_duplicates()

# STEP 7: Create Revenue column
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# STEP 8: Convert date column
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# STEP 9: Extract month
df["InvoiceMonth"] = df["InvoiceDate"].dt.to_period("M")

print("Final cleaned rows:", len(df))

# STEP 10: Save cleaned dataset
df.to_csv("online_retail_cleaned.csv", index=False)

print("Cleaning complete.")