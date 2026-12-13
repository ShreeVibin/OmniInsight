
# ==========================================
# OMNIINSIGHT - EXPLORATORY DATA ANALYSIS
# Module: EDA
# ==========================================

import pandas as pd

# Load dataset
df = pd.read_csv(
    "data/raw/superstore.csv",
    encoding="latin1"
)

print("\n" + "=" * 50)
print("       OMNIINSIGHT - DATA INVESTIGATION")
print("=" * 50)

# 1. Check missing values
print("\n1. MISSING VALUES")
print(df.isnull().sum())

# 2. Check duplicate records
print("\n2. DUPLICATE RECORDS")
print("Duplicates:", df.duplicated().sum())

# 3. Convert date columns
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

print("\n3. DATE VALIDATION")
print("Invalid order dates:", df["Order Date"].isnull().sum())
print("Invalid ship dates:", df["Ship Date"].isnull().sum())

# 4. Calculate business KPIs
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
total_quantity = df["Quantity"].sum()

print("\n4. BUSINESS PERFORMANCE")
print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Total Customers: {total_customers:,}")
print(f"Total Quantity Sold: {total_quantity:,}")

# 5. Sales by category
print("\n5. CATEGORY PERFORMANCE")

category_analysis = df.groupby("Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Quantity=("Quantity", "sum")
).sort_values(
    by="Total_Sales",
    ascending=False
)

print(category_analysis.round(2))

# 6. Top five products by sales
print("\n6. TOP FIVE PRODUCTS")

top_products = df.groupby("Product Name")["Sales"].sum()
top_products = top_products.nlargest(5)

print(top_products.round(2))

# 7. Loss-making transactions
print("\n7. LOSS-MAKING TRANSACTIONS")

loss_transactions = df[df["Profit"] < 0]

print("Number of loss-making rows:", len(loss_transactions))
print("Total loss:", f"${loss_transactions['Profit'].sum():,.2f}")

print("\n" + "=" * 50)
print("       EDA COMPLETED SUCCESSFULLY!")
print("=" * 50)

# ==========================================
# 8. ADVANCED BUSINESS INSIGHTS
# ==========================================

print("\n8. PROFIT MARGIN ANALYSIS")

profit_margin = (
    df["Profit"].sum() / df["Sales"].sum()
) * 100

print(f"Overall Profit Margin: {profit_margin:.2f}%")

# Category-wise profit margin
category_metrics = df.groupby("Category").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
)

category_metrics["Profit_Margin"] = (
    category_metrics["Profit"] /
    category_metrics["Sales"]
) * 100

print("\nCATEGORY PROFIT MARGINS")
print(category_metrics.round(2))

# Regional sales analysis
print("\n9. REGIONAL PERFORMANCE")

regional_analysis = df.groupby("Region").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
).sort_values(
    by="Sales",
    ascending=False
)

print(regional_analysis.round(2))

# Discount analysis
print("\n10. DISCOUNT ANALYSIS")

discount_analysis = df.groupby("Discount").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
).sort_values(by="Discount")

print(discount_analysis.round(2))

# ==========================================
# OMNIINSIGHT - ADVANCED BUSINESS ANALYSIS
# ==========================================

# 8. OVERALL PROFIT MARGIN

print("\n8. OVERALL PROFIT MARGIN")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

profit_margin = (total_profit / total_sales) * 100

print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Profit Margin: {profit_margin:.2f}%")


# 9. CATEGORY-WISE PROFIT MARGIN

print("\n9. CATEGORY PROFITABILITY")

category_metrics = df.groupby("Category").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
)

category_metrics["Profit_Margin"] = (
    category_metrics["Profit"] /
    category_metrics["Sales"]
) * 100

print(category_metrics.round(2))


# 10. REGIONAL PERFORMANCE

print("\n10. REGIONAL PERFORMANCE")

regional_analysis = df.groupby("Region").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order ID", "nunique")
).sort_values(
    by="Total_Sales",
    ascending=False
)

print(regional_analysis.round(2))


# 11. DISCOUNT IMPACT ANALYSIS

print("\n11. DISCOUNT IMPACT")

discount_analysis = df.groupby("Discount").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Transaction_Count=("Order ID", "count")
).sort_index()

print(discount_analysis.round(2))


# 12. LOSS-MAKING PRODUCT ANALYSIS

print("\n12. LOSS-MAKING PRODUCTS")

loss_products = df.groupby("Product Name").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)

loss_products = loss_products[
    loss_products["Total_Profit"] < 0
].sort_values(
    by="Total_Profit",
    ascending=True
)

print("\nTOP 10 LOSS-MAKING PRODUCTS")
print(loss_products.head(10).round(2))


# 13. SAVE ANALYSIS RESULTS

print("\n13. EXPORTING ANALYSIS RESULTS")

category_metrics.to_csv(
    "reports/category_analysis.csv"
)

regional_analysis.to_csv(
    "reports/regional_analysis.csv"
)

discount_analysis.to_csv(
    "reports/discount_analysis.csv"
)

loss_products.to_csv(
    "reports/loss_product_analysis.csv"
)

print("\nAnalysis reports exported successfully!")

print("\n===== ADVANCED EDA COMPLETED =====")
