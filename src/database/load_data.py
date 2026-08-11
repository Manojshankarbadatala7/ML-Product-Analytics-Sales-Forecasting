"""
AI-Powered Product Analytics Platform

Load Dataset into MySQL
"""

import pandas as pd
from sqlalchemy import create_engine

# =====================================================
# MySQL Configuration
# =====================================================

USERNAME = "root"
PASSWORD = "root"
HOST = "localhost"
PORT = "3307"
DATABASE = "ai_product_analytics"

# =====================================================
# Dataset Path
# =====================================================

INPUT_FILE = "data/processed/feature_engineered_online_retail.csv"

# =====================================================
# Connect to MySQL
# =====================================================

engine = create_engine(
    f"mysql+pymysql://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"
)

print("=" * 60)
print("Loading Dataset")
print("=" * 60)

# =====================================================
# Read CSV
# =====================================================

df = pd.read_csv(INPUT_FILE, low_memory=False)

print(f"Rows Loaded : {len(df)}")
print(f"Columns : {len(df.columns)}")

# =====================================================
# Upload to MySQL
# =====================================================

df.to_sql(
    name="sales",
    con=engine,
    if_exists="append",
    index=False,
    chunksize=5000,
    method="multi"
)

print("\n" + "=" * 60)
print("DATA LOADED SUCCESSFULLY")
print("=" * 60)
print(f"Total Rows Inserted : {len(df)}")