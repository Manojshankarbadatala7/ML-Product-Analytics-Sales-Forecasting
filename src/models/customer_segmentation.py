"""
============================================================
AI-Powered Product Analytics Platform

Advanced Customer Segmentation
============================================================
"""

import joblib
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


class CustomerSegmentation:

    def __init__(self, dataframe, images_path, reports_path):

        self.df = dataframe
        self.images_path = images_path
        self.reports_path = reports_path

    def prepare_customer_data(self):

        customer_df = (
            self.df
            .groupby("Customer_ID")
            .agg({
                "Revenue": "sum",
                "Quantity": "sum",
                "Invoice_Total": "mean"
            })
            .reset_index()
        )

        return customer_df

    # =====================================================
    # Elbow Method
    # =====================================================

    def elbow_method(self, scaled_features):

        inertia = []

        for k in range(1, 11):

            model = KMeans(
                n_clusters=k,
                random_state=42,
                n_init=10
            )

            model.fit(scaled_features)

            inertia.append(model.inertia_)

        plt.figure(figsize=(8, 5))

        plt.plot(
            range(1, 11),
            inertia,
            marker="o",
            linewidth=2,
            color="#E63946"
        )

        plt.title("Elbow Method for Optimal K", fontsize=15, weight="bold")
        plt.xlabel("Number of Clusters")
        plt.ylabel("Inertia")
        plt.grid(alpha=0.3)

        plt.tight_layout()

        plt.savefig(
            self.images_path / "13_elbow_method.png",
            dpi=300
        )

        plt.close()

        print("✓ Elbow Method")

    # =====================================================
    # Customer Segmentation
    # =====================================================

    def perform_segmentation(self):

        customer_df = self.prepare_customer_data()

        features = customer_df[
            ["Revenue", "Quantity", "Invoice_Total"]
        ]

        scaler = StandardScaler()

        scaled_features = scaler.fit_transform(features)

        self.elbow_method(scaled_features)

        model = KMeans(
            n_clusters=3,
            random_state=42,
            n_init=10
        )

        customer_df["Cluster"] = model.fit_predict(
            scaled_features
        )

        cluster_order = (
            customer_df
            .groupby("Cluster")["Revenue"]
            .mean()
            .sort_values()
            .index
        )

        labels = {
            cluster_order[0]: "Low Value",
            cluster_order[1]: "Medium Value",
            cluster_order[2]: "High Value"
        }

        customer_df["Segment"] = customer_df["Cluster"].map(labels)

        summary = (
            customer_df
            .groupby("Segment")
            .agg({
                "Revenue": "mean",
                "Quantity": "mean",
                "Invoice_Total": "mean",
                "Customer_ID": "count"
            })
            .rename(columns={
                "Customer_ID": "Customers"
            })
        )

        summary.to_csv(
            self.reports_path / "customer_segment_summary.csv"
        )

        customer_df.to_csv(
            self.reports_path / "customer_segments.csv",
            index=False
        )

        joblib.dump(
            model,
            self.reports_path / "customer_segmentation_model.pkl"
        )

        # =====================================================
        # Customer Segments Visualization
        # =====================================================

        plt.figure(figsize=(12, 7))

        colors = {
            "High Value": "#E63946",
            "Medium Value": "#F4A261",
            "Low Value": "#457B9D"
        }

        for segment in ["High Value", "Medium Value", "Low Value"]:

            data = customer_df[
                customer_df["Segment"] == segment
            ]

            plt.scatter(
                data["Revenue"],
                data["Quantity"],
                s=70,
                alpha=0.75,
                color=colors[segment],
                edgecolors="black",
                linewidth=0.5,
                label=f"{segment} ({len(data)})"
            )

        plt.title(
            "Customer Segmentation using K-Means",
            fontsize=16,
            weight="bold"
        )

        plt.xlabel(
            "Total Revenue (€)",
            fontsize=12
        )

        plt.ylabel(
            "Total Quantity Purchased",
            fontsize=12
        )

        plt.grid(alpha=0.3)

        plt.legend(
            title="Customer Groups",
            fontsize=10
        )

        plt.tight_layout()

        plt.savefig(
            self.images_path / "14_customer_segments.png",
            dpi=300
        )

        plt.close()

        print("✓ Customer Segmentation")

    # =====================================================
    # Run
    # =====================================================

    def run(self):

        print("\n" + "=" * 60)
        print("GENERATING CUSTOMER SEGMENTATION")
        print("=" * 60)

        self.perform_segmentation()

        print("\nCustomer Segmentation Completed Successfully!")