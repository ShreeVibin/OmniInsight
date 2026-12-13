
# ==========================================
# OMNIINSIGHT
# MODULE: DATA PREPARATION
# ==========================================

import pandas as pd

print("OMNIINSIGHT - DATA PREPARATION")

# Load raw dataset
df = pd.read_csv(
    "data/raw/superstore.csv",
    encoding="latin1"
)

# Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="%m/%d/%Y",
    errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    format="%m/%d/%Y",
    errors="coerce"
)

# Create new analytical columns
df["Order Year"] = df["Order Date"].dt.year

df["Order Month"] = df["Order Date"].dt.month

df["Order Month Name"] = df["Order Date"].dt.month_name()

df["Shipping Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

# Validate processed data
print("\nPROCESSED DATA INFORMATION")
print(df.info())

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nNEW COLUMNS")
print(df[
    ["Order Date", "Order Year",
     "Order Month", "Order Month Name",
     "Shipping Days"]
].head())

# Export processed dataset
output_path = "data/processed/superstore_cleaned.csv"

df.to_csv(output_path, index=False)

print("\nCLEANED DATA EXPORTED SUCCESSFULLY!")
print("Total Records:", len(df))
print("Output File:", output_path)
