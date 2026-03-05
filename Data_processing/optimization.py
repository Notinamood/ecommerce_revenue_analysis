import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("online_retail_cleaned.csv")


# 1️ FIX DATA TYPES (CRITICAL PROFESSIONAL STEP)


# Keep IDs as strings
df["InvoiceNo"] = df["InvoiceNo"].astype(str)
df["CustomerID"] = df["CustomerID"].astype(str)
df["StockCode"] = df["StockCode"].astype(str)

# Convert date properly
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])


# 2️ REMOVE ANY ZERO VALUES (Extra Safety Check)


df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]


# 3️ OUTLIER TREATMENT (IQR METHOD - PROFESSIONAL)


def remove_outliers_iqr(data, column):
    Q1 = data[column].quantile(0.25)
    Q3 = data[column].quantile(0.75)
    IQR = Q3 - Q1
    
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    return data[(data[column] >= lower_bound) & (data[column] <= upper_bound)]

# Apply on Quantity and UnitPrice
df = remove_outliers_iqr(df, "Quantity")
df = remove_outliers_iqr(df, "UnitPrice")


# 4️ FEATURE ENGINEERING (ADVANCED)


# Revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Extract time-based features
df["Year"] = df["InvoiceDate"].dt.year
df["Month"] = df["InvoiceDate"].dt.month
df["Day"] = df["InvoiceDate"].dt.day
df["Hour"] = df["InvoiceDate"].dt.hour
df["DayOfWeek"] = df["InvoiceDate"].dt.day_name()
df["Quarter"] = df["InvoiceDate"].dt.quarter

# Weekend flag
df["IsWeekend"] = df["DayOfWeek"].isin(["Saturday", "Sunday"]).astype(int)


# 5️ CHECK FOR FINAL DUPLICATES


df = df.drop_duplicates()


# 6️ FINAL VALIDATION


print("Final Shape:", df.shape)
print("\nMissing Values:\n", df.isnull().sum())
print("\nData Types:\n", df.dtypes)
print("\nSummary:\n", df.describe())


df.to_csv("online_retail_optimized.csv", index=False)