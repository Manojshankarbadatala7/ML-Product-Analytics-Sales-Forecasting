"""
==============================================================
AI-Powered Product Analytics Platform

Revenue Analysis Module

Author : Manoj Shankar
==============================================================
"""

import matplotlib.pyplot as plt


class RevenueAnalysis:

    def __init__(self, dataframe, images_path, reports_path):

        self.df = dataframe

        self.images_path = images_path

        self.reports_path = reports_path

            # ==========================================================
    # Revenue Distribution
    # ==========================================================

    def revenue_distribution(self):

        # Remove only extreme outliers for better visualization
        revenue = self.df["Revenue"]
        revenue = revenue[revenue <= revenue.quantile(0.99)]

        plt.figure(figsize=(10, 6))

        plt.hist(
            revenue,
            bins=50,
            color="tomato",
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


    # ==========================================================
    # Monthly Revenue
    # ==========================================================

    def monthly_revenue(self):

        monthly = (
            self.df
            .groupby("Month_Number")["Revenue"]
            .sum()
            .sort_index()
        )

        plt.figure(figsize=(10, 6))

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


    # ==========================================================
    # Quarterly Revenue
    # ==========================================================

    def quarterly_revenue(self):

        quarterly = (
            self.df
            .groupby("Quarter", sort=True)["Revenue"]
            .sum()
            .reset_index()
       )

        quarters = quarterly["Quarter"]
        revenue = quarterly["Revenue"]

        plt.figure(figsize=(8, 5))

        plt.bar(
            quarters,
            revenue,
            color="steelblue",
            edgecolor="black",
            width=0.6
        )

        from matplotlib.ticker import FuncFormatter

        plt.title("Quarterly Revenue", fontsize=15, weight="bold")
        plt.xlabel("Quarter", fontsize=12)
        plt.ylabel("Revenue (€ Millions)", fontsize=12)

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
                fontsize=9
            )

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

        print("\n" + "=" * 60)
        print("GENERATING REVENUE ANALYSIS")
        print("=" * 60)

        self.revenue_distribution()
        self.monthly_revenue()
        self.quarterly_revenue()

        print("\nRevenue Analysis Completed Successfully!")