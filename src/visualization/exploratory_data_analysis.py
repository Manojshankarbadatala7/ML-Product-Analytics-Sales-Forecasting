"""
==============================================================
AI-Powered Product Analytics Platform
==============================================================

Author : Manoj Shankar

Module :
    Exploratory Data Analysis (EDA)

Description :
    Performs comprehensive business analysis on the sales
    dataset stored inside MySQL.

Outputs
-------
1. Professional Charts
2. Business Reports
3. Dataset Summary

==============================================================
"""

import os
import sys

import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

# ------------------------------------------------------------
# Import Database Reader
# ------------------------------------------------------------

CURRENT_DIR = Path(__file__).resolve().parent

PROJECT_ROOT = CURRENT_DIR.parent

sys.path.append(str(PROJECT_ROOT))

from database.read_data import DatabaseReader

from visualization.revenue_analysis import RevenueAnalysis

from visualization.customer_analysis import CustomerAnalysis

from visualization.product_analysis import ProductAnalysis

from visualization.sales_analysis import SalesAnalysis


from models.customer_segmentation import CustomerSegmentation

from models.sales_forecasting import SalesForecasting

from models.sales_prediction import SalesPrediction

class ExploratoryDataAnalysis:

    """
    Performs business-oriented exploratory data analysis.
    """

    def __init__(self):

        print("\nLoading data from MySQL...\n")

        reader = DatabaseReader()

        self.df = reader.load_sales()

        print("Dataset Loaded Successfully.\n")

        self.images_path = (
            PROJECT_ROOT.parent /
            "images" /
            "eda_charts"
        )

        self.reports_path = (
            PROJECT_ROOT.parent /
            "reports"
        )

        self.images_path.mkdir(
            parents=True,
            exist_ok=True
        )

        self.reports_path.mkdir(
            parents=True,
            exist_ok=True
        )

        plt.style.use("ggplot")

        # ==========================================================
    # Revenue Analysis
    # ==========================================================

    def revenue_distribution(self):

        plt.figure(figsize=(10,6))

        plt.hist(
            self.df["Revenue"],
            bins=50,
            edgecolor="black"
        )

        plt.title("Revenue Distribution")

        plt.xlabel("Revenue")

        plt.ylabel("Frequency")

        plt.tight_layout()

        plt.savefig(
            self.images_path /
            "01_revenue_distribution.png"
        )

        plt.close()

        print("✓ Revenue Distribution")


    def monthly_revenue(self):

        monthly = (
            self.df
            .groupby("Month_Number")["Revenue"]
            .sum()
            .sort_index()
        )

        plt.figure(figsize=(10,6))

        plt.plot(
            monthly.index,
            monthly.values,
            marker="o",
            linewidth=2
        )

        plt.title("Monthly Revenue")

        plt.xlabel("Month")

        plt.ylabel("Revenue")

        plt.grid(True)

        plt.tight_layout()

        plt.savefig(
            self.images_path /
            "02_monthly_revenue.png"
        )

        monthly.to_csv(
            self.reports_path /
            "monthly_revenue.csv"
        )

        plt.close()

        print("✓ Monthly Revenue")


    def quarterly_revenue(self):

        quarterly = (
            self.df
            .groupby("Quarter")["Revenue"]
            .sum()
        )

        plt.figure(figsize=(8,5))

        quarterly.plot(
            kind="bar"
        )

        plt.title("Quarterly Revenue")

        plt.ylabel("Revenue")

        plt.tight_layout()

        plt.savefig(
            self.images_path /
            "03_quarterly_revenue.png"
        )

        plt.close()

        print("✓ Quarterly Revenue")

    # ==========================================================
    # Run Revenue Analysis
    # ==========================================================

    def run(self):

        revenue = RevenueAnalysis(
            self.df,
            self.images_path,
            self.reports_path
        )

        revenue.run()

        customer = CustomerAnalysis(
            self.df,
            self.images_path,
            self.reports_path
        )

        customer.run()

        product = ProductAnalysis(
           self.df,
           self.images_path,
           self.reports_path
        )

        product.run()

        sales = SalesAnalysis(
           self.df,
           self.images_path,
           self.reports_path
        )

        sales.run()

        segmentation = CustomerSegmentation(
           self.df,
           self.images_path,
           self.reports_path
        )

        segmentation.run()

        forecast = SalesForecasting(
           self.df,
           self.images_path,
           self.reports_path
        )

        forecast.run()

        prediction = SalesPrediction(

           self.df,
           self.images_path,
           self.reports_path

        )   

        prediction.run()

 # ==========================================================
# Main Function
# ==========================================================

def main():

    eda = ExploratoryDataAnalysis()

    eda.run()


if __name__ == "__main__":

    main()