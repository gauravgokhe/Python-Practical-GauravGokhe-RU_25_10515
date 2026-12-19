# Name: Gaurav Gokhe
# Roll Number: RU-25-10515
# Unit: 5
# Question Number: 5.1
# End-to-End Sales Data Cleaning & Aggregation
# Create a Pandas DataFrame of at least 15 sales
# transactions (Order_ID, Date, Region, Category,
# Product, Units_Sold, Unit_Price) containing
# intentional missing values (NaN) and 2 duplicate rows.
# Remove duplicates, impute missing values using column
# median/mode, compute Total_Sales via Series arithmetic
# & data alignment, filter using loc/iloc, and produce
# grouped summaries (groupby + agg: sum, mean, count)
# by Region and Category along with describe().

import pandas as pd
import numpy as np
from pathlib import Path

folder = Path(__file__).resolve().parent
df = pd.DataFrame({
    "Order_ID": range(1, 16),
    "Date": pd.date_range("2026-12-01", periods=15),
    "Region": ["North", "South", "East", "West", "North"] * 3,
    "Category": ["Electronics", "Clothing", "Food"] * 5,
    "Product": ["Mouse", "Shirt", "Rice"] * 5,
    "Units_Sold": [2, 4, 5, 3, 6, np.nan, 8, 2, 4, 7, 3, 9, 4, 5, 6],
    "Unit_Price": [500, 800, 60, 500, 800, 60, 500, np.nan, 60, 500, 800, 60, 500, 800, 60]
})
df.loc[3, "Region"] = np.nan
df.loc[7, "Product"] = np.nan
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)
df.to_csv(folder / "sales_raw.csv", index=False)
print("Original data:\n", df)

df = df.drop_duplicates().copy()
for column in ["Units_Sold", "Unit_Price"]:
    df[column] = df[column].fillna(df[column].median())
for column in ["Region", "Category", "Product"]:
    df[column] = df[column].fillna(df[column].mode()[0])

# Pandas aligns the two Series by their row index.
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
print("\nClean data:\n", df)
print("\nSales above 2000 (loc):\n", df.loc[df["Total_Sales"] > 2000])
print("\nFirst 3 rows (iloc):\n", df.iloc[:3])
region = df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"])
category = df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"])
combined = df.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"])
print("\nBy region:\n", region)
print("\nBy category:\n", category)
print("\nBy region and category:\n", combined)
print("\nDescription:\n", df.describe())

df.to_csv(folder / "sales_clean.csv", index=False)
region.to_csv(folder / "region_summary.csv")
category.to_csv(folder / "category_summary.csv")
combined.to_csv(folder / "region_category_summary.csv")
df.describe().to_csv(folder / "sales_description.csv")
