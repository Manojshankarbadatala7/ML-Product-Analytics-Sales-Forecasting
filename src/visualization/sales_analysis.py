"""
============================================================
AI-Powered Product Analytics Platform

Sales Analysis Module

Author : Manoj Shankar
============================================================
"""

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter


class SalesAnalysis:

    def __init__(self, dataframe, images_path, reports_path):

        self.df = dataframe
        self.images_path = images_path
        self.reports_path = reports_path

    # ==========================================================
    # Sales by Country
    # ==========================================================

    def sales_by_country(self):

        country_sales = (
            self.df
            .groupby("Country")["Revenue"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        countries = country_sales["Country"]
        revenue = country_sales["Revenue"]

        plt.figure(figsize=(12, 6))

        plt.bar(
            countries,
            revenue,
            color="royalblue",
            edgecolor="black"
        )

        plt.title("Top 10 Countries by Revenue", fontsize=15, weight="bold")
        plt.xlabel("Country", fontsize=12)
        plt.ylabel("Revenue (€ Millions)", fontsize=12)

        plt.xticks(rotation=30, ha="right")

        plt.gca().yaxis.set_major_formatter(
            FuncFormatter(lambda x, pos: f"€{x/1_000_000:.1f}M")
        )

        plt.grid(axis="y", alpha=0.3)

        for i, value in enumerate(revenue):
            plt.text(
                i,
                value,
                f"€{value/1_000_000:.2f}M",
                ha="center",
                va="bottom",
                fontsize=8
            )

        plt.tight_layout()

        plt.savefig(
            self.images_path /
            "10_sales_by_country.png"
        )

        plt.close()

        country_sales.to_csv(
            self.reports_path /
            "sales_by_country.csv",
            index=False
        )

        print("✓ Sales by Country")

    # ==========================================================
    # Monthly Sales
    # ==========================================================

    def monthly_sales(self):

        monthly_sales = (
            self.df
            .groupby(["Month_Number", "Month"])["Revenue"]
            .sum()
            .reset_index()
            .sort_values("Month_Number")
        )

        months = monthly_sales["Month"]
        revenue = monthly_sales["Revenue"]

        plt.figure(figsize=(10, 6))

        plt.plot(
            months,
            revenue,
            marker="o",
            color="green",
            linewidth=2
        )

        plt.title("Monthly Revenue", fontsize=15, weight="bold")
        plt.xlabel("Month", fontsize=12)
        plt.ylabel("Revenue (€ Millions)", fontsize=12)

        plt.xticks(rotation=45)

        plt.grid(alpha=0.3)

        plt.gca().yaxis.set_major_formatter(
            FuncFormatter(lambda x, pos: f"€{x/1_000_000:.1f}M")
        )

        plt.tight_layout()

        plt.savefig(
            self.images_path /
            "11_monthly_sales.png"
        )

        plt.close()

        monthly_sales.to_csv(
            self.reports_path /
            "monthly_sales.csv",
            index=False
        )

        print("✓ Monthly Sales")

    # ==========================================================
    # Sales by Season
    # ==========================================================

    def seasonal_sales(self):

        seasonal_sales = (
            self.df
            .groupby("Season")["Revenue"]
            .sum()
            .sort_values(ascending=False)
        )

        colors = [
            "#4E79A7",  # Blue
            "#F28E2B",  # Orange
            "#59A14F",  # Green
            "#E15759"   # Red
        ]

        plt.figure(figsize=(9, 7))

        wedges, texts, autotexts = plt.pie(
            seasonal_sales,
            labels=seasonal_sales.index,
            autopct="%1.1f%%",
            startangle=90,
            colors=colors,
            explode=[0.05] * len(seasonal_sales),
            shadow=True,
            wedgeprops={
                "edgecolor": "white",
                "linewidth": 1
            }
        )

        plt.setp(texts, fontsize=11)

        plt.setp(
            autotexts,
            fontsize=10,
            weight="bold",
            color="white"
        )

        plt.title(
            "Revenue Contribution by Season",
            fontsize=15,
            weight="bold"
        )

        plt.tight_layout()

        plt.savefig(
            self.images_path /
            "12_seasonal_sales.png"
        )

        plt.close()

        seasonal_sales.to_csv(
            self.reports_path /
            "seasonal_sales.csv",
            index=False
        )

        print("✓ Seasonal Sales")

    # ==========================================================
    # Run Sales Analysis
    # ==========================================================

    def run(self):

        print("\n" + "=" * 60)
        print("GENERATING SALES ANALYSIS")
        print("=" * 60)

        self.sales_by_country()
        self.monthly_sales()
        self.seasonal_sales()

        print("\nSales Analysis Completed Successfully!")