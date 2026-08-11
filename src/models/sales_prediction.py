"""
AI-Powered Product Analytics Platform

Sales Prediction Module
"""

import joblib
import matplotlib.pyplot as plt
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


class SalesPrediction:

    def __init__(self, dataframe, images_path, reports_path):

        self.df = dataframe
        self.images_path = images_path
        self.reports_path = reports_path

    # -------------------------
    # Prepare Data
    # -------------------------

    def prepare_data(self):

        features = [
            "Quantity",
            "Price",
            "Country",
            "Customer_Type",
            "Season",
            "Month",
            "Quarter"
        ]

        target = "Invoice_Total"

        data = self.df[features + [target]].copy()

        X = data[features]
        y = data[target]

        categorical_features = [
            "Country",
            "Customer_Type",
            "Season",
            "Month",
            "Quarter"
        ]

        preprocessor = ColumnTransformer(
            transformers=[
                (
                    "cat",
                    OneHotEncoder(handle_unknown="ignore"),
                    categorical_features
                )
            ],
            remainder="passthrough"
        )

        return X, y, preprocessor

    # -------------------------
    # Train Model
    # -------------------------

    def train_model(self, X, y, preprocessor):

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )

        model = Pipeline(
            [
                ("preprocessor", preprocessor),

                (
                    "regressor",
                    RandomForestRegressor(
                        n_estimators=100,
                        random_state=42
                    )
                )

            ]
        )

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        mae = mean_absolute_error(y_test, predictions)

        rmse = mean_squared_error(
            y_test,
            predictions
        ) ** 0.5

        r2 = r2_score(
            y_test,
            predictions
        )

        print(f"MAE  : {mae:.2f}")
        print(f"RMSE : {rmse:.2f}")
        print(f"R²   : {r2:.4f}")

        return model, X_test, y_test, predictions

    # -------------------------
    # Save Results
    # -------------------------

    def save_results(self, model, X_test, y_test, predictions):

        # Complete Results
        results = pd.DataFrame({
            "Actual": y_test.values,
            "Predicted": predictions
        })

        results.to_csv(
            self.reports_path / "sales_prediction_results.csv",
            index=False
        )

        # Sample Results (First 100 Rows)
        sample_results = (
            results
            .head(100)
            .reset_index(drop=True)
        )

        sample_results.insert(
            0,
            "Sample_ID",
            range(1, len(sample_results) + 1)
        )

        sample_results.to_csv(
            self.reports_path / "sales_prediction_sample.csv",
            index=False
        )

        # Save Model
        joblib.dump(
            model,
            self.reports_path / "sales_prediction_model.pkl"
        )

        # Prediction Plot
        plt.figure(figsize=(8, 6))

        plt.scatter(
            y_test,
            predictions,
            alpha=0.6
        )

        plt.plot(
            [y_test.min(), y_test.max()],
            [y_test.min(), y_test.max()],
            "r--"
        )

        plt.title("Actual vs Predicted Sales")
        plt.xlabel("Actual Invoice Total")
        plt.ylabel("Predicted Invoice Total")

        plt.tight_layout()

        plt.savefig(
            self.images_path / "16_sales_prediction.png"
        )

        plt.close()

    # -------------------------
    # Run
    # -------------------------

    def run(self):

        print("\n" + "=" * 60)
        print("GENERATING SALES PREDICTION")
        print("=" * 60)

        X, y, preprocessor = self.prepare_data()

        model, X_test, y_test, predictions = self.train_model(
            X,
            y,
            preprocessor
        )

        self.save_results(
            model,
            X_test,
            y_test,
            predictions
        )

        print("\nSales Prediction Completed Successfully!")