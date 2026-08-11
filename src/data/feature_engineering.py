"""
AI-Powered Product Analytics Platform

Phase 5 - Feature Engineering

This script creates new business features
from the cleaned retail dataset.
"""

from pathlib import Path
import pandas as pd


# -------------------------------------------------
# Project Paths
# -------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "clean_online_retail.csv"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "data"
    / "processed"
)

OUTPUT_FILE = OUTPUT_DIR / "feature_engineered_online_retail.csv"


# -------------------------------------------------
# Load Dataset
# -------------------------------------------------

print("=" * 60)
print("Loading Clean Dataset")
print("=" * 60)

df = pd.read_csv(INPUT_FILE)

print(f"Dataset Shape : {df.shape}")


# -------------------------------------------------
# Convert Date
# -------------------------------------------------

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])


# -------------------------------------------------
# Revenue
# -------------------------------------------------

df["Revenue"] = df["Quantity"] * df["Price"]


# -------------------------------------------------
# Date Features
# -------------------------------------------------

df["Year"] = df["InvoiceDate"].dt.year

df["Month_Number"] = df["InvoiceDate"].dt.month

df["Month"] = df["InvoiceDate"].dt.month_name()

df["Quarter"] = "Q" + df["InvoiceDate"].dt.quarter.astype(str)

df["Day"] = df["InvoiceDate"].dt.day_name()

df["Weekend"] = df["Day"].isin(
    ["Saturday", "Sunday"]
)


# -------------------------------------------------
# Customer Type
# -------------------------------------------------

df["Customer_Type"] = df["Customer_ID"].apply(
    lambda x: "Guest" if x == 0 else "Registered"
)


# -------------------------------------------------
# Season
# -------------------------------------------------

def get_season(month):

    if month in [12, 1, 2]:
        return "Winter"

    elif month in [3, 4, 5]:
        return "Spring"

    elif month in [6, 7, 8]:
        return "Summer"

    return "Autumn"


df["Season"] = df["Month_Number"].apply(get_season)


# -------------------------------------------------
# Average Order Value
# -------------------------------------------------

invoice_totals = (
    df.groupby("Invoice")["Revenue"]
      .sum()
)

df["Invoice_Total"] = df["Invoice"].map(invoice_totals)


# -------------------------------------------------
# Save Dataset
# -------------------------------------------------

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df.to_csv(
    OUTPUT_FILE,
    index=False
)

print("\n" + "=" * 60)
print("Feature Engineering Completed Successfully")
print("=" * 60)

print(f"\nFinal Shape : {df.shape}")

print(f"\nNew Columns Added :")

new_columns = [
    "Revenue",
    "Year",
    "Month_Number",
    "Month",
    "Quarter",
    "Day",
    "Weekend",
    "Customer_Type",
    "Season",
    "Invoice_Total"
]

for column in new_columns:
    print(f"✓ {column}")

print(f"\nSaved To:\n{OUTPUT_FILE}")