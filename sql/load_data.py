import pandas as pd
from sqlalchemy import create_engine

print("OMNIINSIGHT - SQL DATA LOADING")

# 1. Load the cleaned dataset
df = pd.read_csv(
    "data/processed/superstore_cleaned.csv"
)

print("CSV loaded successfully!")
print("Total records:", len(df))

# 2. Create the SQLite database
engine = create_engine(
    "sqlite:///sql/omniinsight.db"
)

# 3. Load data into a SQL table
df.to_sql(
    "superstore",
    engine,
    if_exists="replace",
    index=False
)

print("\nData loaded into SQLite successfully!")

# 4. Verify the number of records
result = pd.read_sql(
    "SELECT COUNT(*) AS total_records FROM superstore",
    engine
)

print("\nDATABASE VERIFICATION")
print(result)

print("\nOMNIINSIGHT SQL DATABASE READY!")