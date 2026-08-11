"""
============================================================
AI-Powered Product Analytics Platform

Product Analysis Module

Author : Manoj Shankar
============================================================
"""

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


class ProductAnalysis:

    def __init__(self, dataframe, images_path, reports_path):

        self.df = dataframe
        self.images_path = images_path
        self.reports_path = reports_path

    # ==========================================================
    # Top Products by Revenue
    # ==========================================================

    def top_products(self):

        # Remove non-product entries
        filtered_df = self.df[
            ~self.df["Description"].isin(
                ["Manual", "POSTAGE", "DOTCOM POSTAGE"]
            )
        ]

        top_products = (
            filtered_df
            .groupby("Description")["Revenue"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        products = top_products["Description"]
        revenue = top_products["Revenue"]

        plt.figure(figsize=(13, 6))

        bars = plt.bar(
            products,
            revenue,
            color="royalblue",
            edgecolor="black"
        )

        plt.title(
            "Top 10 Products by Revenue",
            fontsize=15,
            weight="bold"
        )

        plt.xlabel("Product", fontsize=12)
        plt.ylabel("Revenue (€ Millions)", fontsize=12)

        plt.xticks(rotation=35, ha="right")

        plt.gca().yaxis.set_major_formatter(
            FuncFormatter(
                lambda x, pos: f"€{x/1_000_000:.2f}M"
            )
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
            "07_top_products.png"
        )

        plt.close()

        top_products.to_csv(
            self.reports_path /
            "top_products.csv",
            index=False
        )

        print("✓ Top Products by Revenue")
            # ==========================================================
    # Top Products by Quantity Sold
    # ==========================================================

    def top_quantity_products(self):

        # Remove non-product entries
        filtered_df = self.df[
            ~self.df["Description"].isin(
                ["Manual", "POSTAGE", "DOTCOM POSTAGE"]
            )
        ]

        top_quantity = (
            filtered_df
            .groupby("Description")["Quantity"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        products = top_quantity["Description"]
        quantity = top_quantity["Quantity"]

        plt.figure(figsize=(13, 6))

        bars = plt.bar(
            products,
            quantity,
            color="darkorange",
            edgecolor="black"
        )

        plt.title(
            "Top 10 Products by Quantity Sold",
            fontsize=15,
            weight="bold"
        )

        plt.xlabel("Product", fontsize=12)
        plt.ylabel("Quantity Sold", fontsize=12)

        plt.xticks(rotation=35, ha="right")

        plt.grid(axis="y", alpha=0.3)

        for bar in bars:

            value = bar.get_height()

            plt.text(
                bar.get_x() + bar.get_width()/2,
                value,
                f"{int(value):,}",
                ha="center",
                va="bottom",
                fontsize=8
            )

        plt.tight_layout()

        plt.savefig(
            self.images_path /
            "08_top_quantity_products.png"
        )

        plt.close()

        top_quantity.to_csv(
            self.reports_path /
            "top_quantity_products.csv",
            index=False
        )

        print("✓ Top Quantity Products")

    # ==========================================================
    # Revenue Contribution of Top Products
    # ==========================================================

    def product_distribution(self):

        filtered_df = self.df[
            ~self.df["Description"].isin(
                ["Manual", "POSTAGE", "DOTCOM POSTAGE"]
            )
        ]

        product_distribution = (
            filtered_df
            .groupby("Description")["Revenue"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )

        colors = [
            "#4E79A7",
            "#F28E2B",
            "#59A14F",
            "#E15759",
            "#76B7B2",
            "#EDC948",
            "#B07AA1",
            "#FF9DA7",
            "#9C755F",
            "#BAB0AC"
        ]

        plt.figure(figsize=(9, 8))

        wedges, texts, autotexts = plt.pie(
            product_distribution,
            labels=product_distribution.index,
            autopct="%1.1f%%",
            startangle=90,
            colors=colors,
            explode=[0.04] * len(product_distribution),
            shadow=True,
            wedgeprops={
                "edgecolor": "white",
                "linewidth": 1
            }
        )

        plt.setp(texts, fontsize=10)

        plt.setp(
            autotexts,
            fontsize=9,
            weight="bold",
            color="white"
        )

        plt.title(
            "Revenue Contribution of Top Products",
            fontsize=15,
            weight="bold"
        )

        plt.tight_layout()

        plt.savefig(
            self.images_path /
            "09_product_distribution.png"
        )

        plt.close()

        product_distribution.to_csv(
            self.reports_path /
            "product_distribution.csv",
            index=True
        )

        print("✓ Product Distribution")

    # ==========================================================
    # Run Product Analysis
    # ==========================================================

    def run(self):

        print("\n" + "=" * 60)
        print("GENERATING PRODUCT ANALYSIS")
        print("=" * 60)

        self.top_products()
        self.top_quantity_products()
        self.product_distribution()

        print("\nProduct Analysis Completed Successfully!")