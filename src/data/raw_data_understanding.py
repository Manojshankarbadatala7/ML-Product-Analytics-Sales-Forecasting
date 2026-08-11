"""
AI-Powered Product Analytics Platform

Phase 3 - Data Understanding

This script explores the raw datasets before
performing any cleaning or preprocessing.
"""

import pandas as pd
from pathlib import Path


# -------------------------------------------------
# Project Paths
# -------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

ONLINE_RETAIL_PATH = (
    PROJECT_ROOT /
    "data" /
    "raw" /
    "online_retail" /
    "online_retail_II.xlsx"
)

PRODUCT_REVIEW_PATH = (
    PROJECT_ROOT /
    "data" /
    "raw" /
    "product_reviews" /
    "Womens Clothing E-Commerce Reviews.csv"
)


# -------------------------------------------------
# Helper Function
# -------------------------------------------------

def explore_dataset(df, name):
    print("\n" + "=" * 70)
    print(f"{name}")
    print("=" * 70)

    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nFirst Five Rows:")
    print(df.head())


# -------------------------------------------------
# Load Datasets
# -------------------------------------------------

print("\nLoading Online Retail Dataset...")

online_retail = pd.read_excel(
    ONLINE_RETAIL_PATH,
    sheet_name=0
)

print("Done.")


print("\nLoading Product Reviews Dataset...")

reviews = pd.read_csv(PRODUCT_REVIEW_PATH)

print("Done.")


# -------------------------------------------------
# Explore
# -------------------------------------------------

explore_dataset(
    online_retail,
    "ONLINE RETAIL DATASET"
)

explore_dataset(
    reviews,
    "PRODUCT REVIEWS DATASET"
)

print("\nData understanding completed successfully.")