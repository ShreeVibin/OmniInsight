
# ==========================================
# OMNIINSIGHT - DATA ANALYSIS
# Module: Dataset Integration
# ==========================================

import pandas as pd

print("\nWELCOME TO OMNIINSIGHT")
print("-" * 40)

# Step 1: Load the dataset
file_path = "data/raw/superstore.csv"

df = pd.read_csv(file_path, encoding="latin1")

# Step 2: Display first five records
print("\nFIRST FIVE RECORDS")
print(df.head())

# Step 3: Display dataset dimensions
print("\nDATASET SIZE")
print("Rows and Columns:", df.shape)

# Step 4: Display column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())

# Step 5: Display dataset information
print("\nDATASET INFORMATION")
df.info()

print("\nDATASET LOADED SUCCESSFULLY!")
