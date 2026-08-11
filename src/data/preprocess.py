"""
AI-Powered Product Analytics Platform

Phase 4 - Data Preprocessing

Reads the raw Online Retail dataset,
cleans it, and saves a processed version.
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
    / "raw"
    / "online_retail"
    / "online_retail_II.xlsx"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "data"
    / "processed"
)

OUTPUT_FILE = OUTPUT_DIR / "clean_online_retail.csv"


# -------------------------------------------------
# Load Dataset
# -------------------------------------------------

print("=" * 60)
print("Loading Online Retail Dataset")
print("=" * 60)

df = pd.read_excel(INPUT_FILE)

print(f"Original Shape : {df.shape}")


# -------------------------------------------------
# Standardize Column Names
# -------------------------------------------------

df.columns = (
    df.columns
      .str.strip()
      .str.replace(" ", "_")
)

print("\nColumns standardized.")


# -------------------------------------------------
# Remove Duplicate Rows
# -------------------------------------------------

duplicates = df.duplicated().sum()

print(f"\nDuplicate Rows Found : {duplicates}")

df = df.drop_duplicates()

print(f"Rows After Removing Duplicates : {df.shape}")


# -------------------------------------------------
# Remove Missing Product Descriptions
# -------------------------------------------------

missing_description = df["Description"].isna().sum()

print(f"\nMissing Descriptions : {missing_description}")

df = df.dropna(subset=["Description"])

print(f"Rows After Removing Missing Descriptions : {df.shape}")


# -------------------------------------------------
# Handle Missing Customer IDs
# -------------------------------------------------

missing_customer = df["Customer_ID"].isna().sum()

print(f"\nMissing Customer IDs : {missing_customer}")

df["Customer_ID"] = (
    df["Customer_ID"]
    .fillna(0)
    .astype(int)
)


# -------------------------------------------------
# Remove Invalid Price
# -------------------------------------------------

invalid_price = (df["Price"] <= 0).sum()

print(f"\nInvalid Price Records : {invalid_price}")

df = df[df["Price"] > 0]


# -------------------------------------------------
# Remove Invalid Quantity
# -------------------------------------------------

invalid_quantity = (df["Quantity"] <= 0).sum()

print(f"\nInvalid Quantity Records : {invalid_quantity}")

df = df[df["Quantity"] > 0]


# -------------------------------------------------
# Convert Date
# -------------------------------------------------

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])


# -------------------------------------------------
# Save Clean Dataset
# -------------------------------------------------

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df.to_csv(OUTPUT_FILE, index=False)

print("\n" + "=" * 60)
print("Preprocessing Completed Successfully")
print("=" * 60)

print(f"Final Shape : {df.shape}")
print(f"\nSaved File : {OUTPUT_FILE}")