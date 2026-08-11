"""
==========================================================
AI-Powered Product Analytics Platform
==========================================================

Author : Manoj Shankar

Module : Database Reader

Description:
    Reads the sales dataset from the MySQL database and
    returns it as a Pandas DataFrame for AI and analytics.

==========================================================
"""

import pandas as pd
from sqlalchemy import create_engine


class DatabaseReader:
    """
    Handles reading data from the MySQL database.
    """

    def __init__(self):

        self.username = "root"
        self.password = "root"
        self.host = "localhost"
        self.port = "3307"
        self.database = "ai_product_analytics"

        self.engine = create_engine(
            f"mysql+pymysql://{self.username}:{self.password}"
            f"@{self.host}:{self.port}/{self.database}"
        )

    def load_sales(self):
        """
        Loads the sales table from MySQL.
        """

        query = "SELECT * FROM sales"

        df = pd.read_sql(query, self.engine)

        print("\nColumns in Dataset:")
        print(df.columns.tolist())

        return df


def main():

    print("=" * 60)
    print("AI-Powered Product Analytics Platform")
    print("=" * 60)

    reader = DatabaseReader()

    sales_df = reader.load_sales()

    print("\nDataset Loaded Successfully\n")

    print(f"Rows    : {sales_df.shape[0]}")
    print(f"Columns : {sales_df.shape[1]}")

    print("\nColumn Names\n")

    print(list(sales_df.columns))

    print("\nFirst Five Records\n")

    print(sales_df.head())


if __name__ == "__main__":
    main()