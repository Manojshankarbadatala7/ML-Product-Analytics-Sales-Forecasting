"""
============================================================
AI-Powered Product Analytics Platform

Customer Analysis Module

Author : Manoj Shankar
============================================================
"""

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter


class CustomerAnalysis:

    def __init__(self, dataframe, images_path, reports_path):

        self.df = dataframe
        self.images_path = images_path
        self.reports_path = reports_path

    # ==========================================================
    # Top Customers by Revenue
    # ==========================================================

    def top_customers(self):

        top_customers = (
            self.df[self.df["Customer_ID"] != 0]
            .groupby("Customer_ID")["Revenue"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        customers = top_customers["Customer_ID"].astype(str)
        revenue = top_customers["Revenue"]

        plt.figure(figsize=(12, 6))

        bars = plt.bar(
            customers,
            revenue,
            color="royalblue",
            edgecolor="black"
        )

        plt.title(
            "Top 10 Customers by Revenue",
            fontsize=15,
            weight="bold"
        )

        plt.xlabel("Customer ID", fontsize=12)
        plt.ylabel("Revenue (€ Millions)", fontsize=12)

        plt.gca().yaxis.set_major_formatter(
            FuncFormatter(lambda x, pos: f"€{x/1_000_000:.2f}M")
        )

        plt.grid(axis="y", alpha=0.3)

        for bar in bars:

            value = bar.get_height()

            plt.text(
                bar.get_x() + bar.get_width() / 2,
                value,
                f"€{value/1_000_000:.2f}M",
                ha="center",
                va="bottom",
                fontsize=8
            )

        plt.tight_layout()

        plt.savefig(
            self.images_path /
            "04_top_customers.png"
        )

        plt.close()

        top_customers.to_csv(
            self.reports_path /
            "top_customers.csv",
            index=False
        )

        print("✓ Top Customers by Revenue")
    # ==========================================================
    # Customer Type Distribution
    # ==========================================================

    def customer_type_distribution(self):

        customer_types = (
            self.df["Customer_Type"]
            .value_counts()
        )

        colors = [
            "#4E79A7",
            "#F28E2B"
        ]

        plt.figure(figsize=(8, 8))

        wedges, texts, autotexts = plt.pie(
            customer_types,
            labels=customer_types.index,
            autopct="%1.1f%%",
            startangle=90,
            colors=colors,
            explode=[0.05] * len(customer_types),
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
            "Customer Type Distribution",
            fontsize=15,
            weight="bold"
        )

        plt.tight_layout()

        plt.savefig(
            self.images_path /
            "05_customer_type_distribution.png"
        )

        plt.close()

        customer_types.to_csv(
            self.reports_path /
            "customer_type_distribution.csv",
            index=True
        )

        print("✓ Customer Type Distribution")
    # ==========================================================
    # Top Customers by Number of Orders
    # ==========================================================

    def average_customer_revenue(self):

        top_orders = (
            self.df[self.df["Customer_ID"] != 0]
            .groupby("Customer_ID")["Invoice"]
            .nunique()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        customers = top_orders["Customer_ID"].astype(str)
        orders = top_orders["Invoice"]

        plt.figure(figsize=(12, 6))

        bars = plt.bar(
            customers,
            orders,
            color="seagreen",
            edgecolor="black"
        )

        plt.title(
            "Top 10 Customers by Number of Orders",
            fontsize=15,
            weight="bold"
        )

        plt.xlabel("Customer ID", fontsize=12)
        plt.ylabel("Number of Orders", fontsize=12)

        plt.grid(axis="y", alpha=0.3)

        for bar in bars:
            value = bar.get_height()

            plt.text(
                bar.get_x() + bar.get_width() / 2,
                value,
                f"{int(value)}",
                ha="center",
                va="bottom",
                fontsize=8
            )

        plt.tight_layout()

        plt.savefig(
            self.images_path /
            "06_average_customer_revenue.png"
        )

        plt.close()

        top_orders.to_csv(
            self.reports_path /
            "top_customers_by_orders.csv",
            index=False
        )

        print("✓ Top Customers by Number of Orders")

    # ==========================================================
    # Run Customer Analysis
    # ==========================================================

    def run(self):

        print("\n" + "=" * 60)
        print("GENERATING CUSTOMER ANALYSIS")
        print("=" * 60)

        self.top_customers()
        self.customer_type_distribution()
        self.average_customer_revenue()

        print("\nCustomer Analysis Completed Successfully!")