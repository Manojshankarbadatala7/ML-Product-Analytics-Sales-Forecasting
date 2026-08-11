"""
==========================================================
AI-Powered Product Analytics Platform
==========================================================

Author : Manoj Shankar

Module : Database Data Understanding

Description:
    Analyses the cleaned sales dataset stored in MySQL.
    This module generates a data quality report before
    preprocessing and machine learning.

==========================================================
"""

import os
import sys
import pandas as pd

# --------------------------------------------------------
# Import Database Reader
# --------------------------------------------------------

CURRENT_DIR = os.path.dirname(__file__)
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, ".."))

sys.path.append(PROJECT_ROOT)

from database.read_data import DatabaseReader


class DatabaseDataUnderstanding:

    def __init__(self):

        print("\nLoading data from MySQL...\n")

        reader = DatabaseReader()

        self.df = reader.load_sales()

        print("Dataset Loaded Successfully.\n")


    def dataset_shape(self):

        print("=" * 60)
        print("DATASET SHAPE")
        print("=" * 60)

        print(f"Rows    : {self.df.shape[0]}")
        print(f"Columns : {self.df.shape[1]}")


    def column_information(self):

        print("\n" + "=" * 60)
        print("COLUMN INFORMATION")
        print("=" * 60)

        info = pd.DataFrame({
            "Column": self.df.columns,
            "Data Type": self.df.dtypes.astype(str),
            "Missing Values": self.df.isnull().sum().values,
            "Unique Values": self.df.nunique().values
        })

        print(info)


    def duplicate_rows(self):

        print("\n" + "=" * 60)
        print("DUPLICATE ROWS")
        print("=" * 60)

        print(f"Duplicate Rows : {self.df.duplicated().sum()}")


    def memory_usage(self):

        print("\n" + "=" * 60)
        print("MEMORY USAGE")
        print("=" * 60)

        memory = self.df.memory_usage(deep=True).sum() / 1024**2

        print(f"{memory:.2f} MB")


    def numerical_summary(self):

        print("\n" + "=" * 60)
        print("NUMERICAL SUMMARY")
        print("=" * 60)

        print(self.df.describe())


    def categorical_summary(self):

        print("\n" + "=" * 60)
        print("CATEGORICAL SUMMARY")
        print("=" * 60)

        print(self.df.describe(include="object"))


def main():

    analysis = DatabaseDataUnderstanding()

    analysis.dataset_shape()

    analysis.column_information()

    analysis.duplicate_rows()

    analysis.memory_usage()

    analysis.numerical_summary()

    analysis.categorical_summary()


if __name__ == "__main__":
    main()