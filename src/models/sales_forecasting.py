"""
============================================================
AI-Powered Product Analytics Platform

Sales Forecasting Module

Author : Manoj Shankar
============================================================
"""

import numpy as np
import pandas as pd

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error


class SalesForecasting:

    def __init__(self, dataframe, images_path, reports_path):

        self.df = dataframe
        self.images_path = images_path
        self.reports_path = reports_path

    # ==========================================================
    # Prepare Monthly Revenue
    # ==========================================================

    def prepare_data(self):

        monthly = (
            self.df
            .groupby(["Year", "Month_Number"])["Revenue"]
            .sum()
            .reset_index()
        )

        monthly = (
            monthly
            .sort_values(
                ["Year", "Month_Number"]
            )
            .reset_index(drop=True)
        )

        monthly["Date"] = pd.to_datetime(
            monthly["Year"].astype(str)
            + "-"
            + monthly["Month_Number"].astype(str)
            + "-01"
        )

        monthly["Time"] = np.arange(
            len(monthly)
        )

        # Seasonal features
        monthly["Month_Sin"] = np.sin(
            2 * np.pi * monthly["Month_Number"] / 12
        )

        monthly["Month_Cos"] = np.cos(
            2 * np.pi * monthly["Month_Number"] / 12
        )

        # Lag features
        monthly["Lag_1"] = (
            monthly["Revenue"]
            .shift(1)
        )

        monthly["Lag_3"] = (
            monthly["Revenue"]
            .shift(3)
        )

        # Three-month rolling average
        monthly["Rolling_3"] = (
            monthly["Revenue"]
            .shift(1)
            .rolling(3)
            .mean()
        )

        monthly = (
            monthly
            .dropna()
            .reset_index(drop=True)
        )

        return monthly

    # ==========================================================
    # Train Forecast Model
    # ==========================================================

    def train_model(self, monthly):

        feature_columns = [
            "Time",
            "Month_Number",
            "Month_Sin",
            "Month_Cos",
            "Lag_1",
            "Lag_3",
            "Rolling_3"
        ]

        X = monthly[feature_columns]
        y = monthly["Revenue"]

        split = int(
            len(monthly) * 0.8
        )

        X_train = X.iloc[:split]
        X_test = X.iloc[split:]

        y_train = y.iloc[:split]
        y_test = y.iloc[split:]

        model = RandomForestRegressor(
            n_estimators=200,
            max_depth=10,
            random_state=42,
            n_jobs=-1
        )

        model.fit(
            X_train,
            y_train
        )

        predictions = model.predict(
            X_test
        )

        mae = mean_absolute_error(
            y_test,
            predictions
        )

        rmse = np.sqrt(
            mean_squared_error(
                y_test,
                predictions
            )
        )

        print(
            f"MAE  : {mae:,.2f}"
        )

        print(
            f"RMSE : {rmse:,.2f}"
        )

        # Save evaluation metrics
        metrics = pd.DataFrame({
            "Metric": [
                "MAE",
                "RMSE"
            ],
            "Value": [
                mae,
                rmse
            ]
        })

        metrics.to_csv(
            self.reports_path /
            "sales_forecast_metrics.csv",
            index=False
        )

        # Save test predictions
        test_results = (
            monthly
            .iloc[split:]
            .copy()
        )

        test_results[
            "Predicted_Revenue"
        ] = predictions

        test_results[
            [
                "Date",
                "Revenue",
                "Predicted_Revenue"
            ]
        ].to_csv(
            self.reports_path /
            "sales_forecast_test_predictions.csv",
            index=False
        )

        return model, monthly

    # ==========================================================
    # Future Forecast
    # ==========================================================

    def forecast(self, model, monthly):

        history = monthly[
            ["Date", "Revenue"]
        ].copy()

        future_rows = []

        last_date = (
            history["Date"].iloc[-1]
        )

        for i in range(1, 13):

            future_date = (
                last_date
                + pd.DateOffset(months=i)
            )

            time_value = (
                len(monthly) + i - 1
            )

            month_number = (
                future_date.month
            )

            lag_1 = (
                history["Revenue"].iloc[-1]
            )

            if len(history) >= 3:

                lag_3 = (
                    history["Revenue"]
                    .iloc[-3]
                )

            else:

                lag_3 = lag_1

            rolling_3 = (
                history["Revenue"]
                .tail(3)
                .mean()
            )

            features = pd.DataFrame({

                "Time": [
                    time_value
                ],

                "Month_Number": [
                    month_number
                ],

                "Month_Sin": [
                    np.sin(
                        2
                        * np.pi
                        * month_number
                        / 12
                    )
                ],

                "Month_Cos": [
                    np.cos(
                        2
                        * np.pi
                        * month_number
                        / 12
                    )
                ],

                "Lag_1": [
                    lag_1
                ],

                "Lag_3": [
                    lag_3
                ],

                "Rolling_3": [
                    rolling_3
                ]
            })

            predicted_revenue = (
                model
                .predict(features)[0]
            )

            future_rows.append({

                "Date": future_date,

                "Forecast_Revenue":
                    predicted_revenue
            })

            history = pd.concat(
                [
                    history,

                    pd.DataFrame({
                        "Date": [
                            future_date
                        ],

                        "Revenue": [
                            predicted_revenue
                        ]
                    })
                ],
                ignore_index=True
            )

        future = pd.DataFrame(
            future_rows
        )

        future.to_csv(
            self.reports_path /
            "sales_forecast.csv",
            index=False
        )

        return future

    # ==========================================================
    # Forecast Visualization
    # ==========================================================

    def plot_forecast(
        self,
        monthly,
        future
    ):

        plt.figure(
            figsize=(12, 7)
        )

        plt.plot(
            monthly["Date"],
            monthly["Revenue"],
            marker="o",
            linewidth=2,
            label="Historical Revenue"
        )

        plt.plot(
            future["Date"],
            future["Forecast_Revenue"],
            "--o",
            linewidth=2,
            label="12-Month Forecast"
        )

        plt.axvline(
            monthly["Date"].iloc[-1],
            linestyle=":",
            linewidth=2,
            label="Forecast Start"
        )

        plt.title(
            "Monthly Revenue Forecast",
            fontsize=16,
            weight="bold"
        )

        plt.xlabel(
            "Date",
            fontsize=12
        )

        plt.ylabel(
            "Revenue (€)",
            fontsize=12
        )

        plt.grid(
            alpha=0.3
        )

        plt.legend(
            loc="upper left",
            fontsize=10
        )

        plt.tight_layout()

        plt.savefig(
            self.images_path /
            "15_sales_forecast.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

        print(
            "✓ Sales Forecast Visualization"
        )

    # ==========================================================
    # Run
    # ==========================================================

    def run(self):

        print(
            "\n" + "=" * 60
        )

        print(
            "GENERATING SALES FORECAST"
        )

        print(
            "=" * 60
        )

        monthly = self.prepare_data()

        model, monthly = (
            self.train_model(monthly)
        )

        future = self.forecast(
            model,
            monthly
        )

        self.plot_forecast(
            monthly,
            future
        )

        print(
            "\nSales Forecast Completed Successfully!"
        )