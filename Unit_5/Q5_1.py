# Name: Aditi Sahu
# Roll Number: RU-25-10076
# Unit: 5
# Question Number: 5.1

import pandas as pd
import numpy as np

# Create sales dataset
data = {
    "Order_ID": range(101, 117),
    "Date": [
        "2026-01-01", "2026-01-02", "2026-01-03",
        "2026-01-04", "2026-01-05", "2026-01-06",
        "2026-01-07", "2026-01-08", "2026-01-09",
        "2026-01-10", "2026-01-11", "2026-01-12",
        "2026-01-13", "2026-01-14", "2026-01-15",
        "2026-01-16"
    ],
    "Region": [
        "North", "South", "East", "West",
        "North", "South", "East", "West",
        "North", "South", "East", "West",
        "North", "South", "East", "North"
    ],
    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food", "Electronics"
    ],
    "Product": [
        "Laptop", "Shirt", "Rice", "Mobile",
        "Jeans", "Wheat", "Tablet", "Shoes",
        "Sugar", "Camera", "Jacket", "Oil",
        "Laptop", "Shirt", "Rice", "Mobile"
    ],
    "Units_Sold": [
        2, 5, 10, np.nan, 4, 8, 3, 6,
        12, 2, np.nan, 7, 3, 4, 9, 2
    ],
    "Unit_Price": [
        50000, 800, 60, 25000, np.nan, 50,
        15000, 1200, 45, 30000, 2000,
        150, 50000, 800, 60, 25000
    ]
}

df = pd.DataFrame(data)

# Add two duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("--- ORIGINAL DATA ---")
print(df)

# Remove duplicate records
df = df.drop_duplicates()

# Handle missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

df["Category"] = df["Category"].fillna(
    df["Category"].mode()[0]
)

df["Product"] = df["Product"].fillna(
    df["Product"].mode()[0]
)

# Calculate total sales using Series arithmetic
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\n--- CLEANED DATA ---")
print(df)

# Filter using loc
print("\n--- SALES ABOVE 10000 ---")
print(df.loc[df["Total_Sales"] > 10000])

# Filter using iloc
print("\n--- FIRST FIVE RECORDS ---")
print(df.iloc[:5])

# Group by Region
print("\n--- REGION-WISE SUMMARY ---")
print(
    df.groupby("Region")["Total_Sales"].agg(
        ["sum", "mean", "count"]
    )
)

# Group by Category
print("\n--- CATEGORY-WISE SUMMARY ---")
print(
    df.groupby("Category")["Total_Sales"].agg(
        ["sum", "mean", "count"]
    )
)

# Statistical description
print("\n--- STATISTICAL DESCRIPTION ---")
print(df.describe())

print("\nSales data analysis completed successfully!")
