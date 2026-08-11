import unittest
from pathlib import Path

import pandas as pd

from src.models.customer_segmentation import CustomerSegmentation
from src.models.sales_forecasting import SalesForecasting


class TestCustomerSegmentation(unittest.TestCase):

    def setUp(self):

        self.data = pd.DataFrame({
            "Customer_ID": [1, 1, 2, 2, 3],
            "Revenue": [100, 150, 200, 250, 500],
            "Quantity": [2, 3, 4, 5, 10],
            "Invoice_Total": [100, 150, 200, 250, 500]
        })

        self.images_path = Path("images")
        self.reports_path = Path("reports")

        self.model = CustomerSegmentation(
            self.data,
            self.images_path,
            self.reports_path
        )

    def test_prepare_customer_data(self):

        customer_data = self.model.prepare_customer_data()

        self.assertEqual(
            len(customer_data),
            3
        )

        self.assertIn(
            "Customer_ID",
            customer_data.columns
        )

        self.assertIn(
            "Revenue",
            customer_data.columns
        )

        self.assertIn(
            "Quantity",
            customer_data.columns
        )

        self.assertIn(
            "Invoice_Total",
            customer_data.columns
        )

    def test_customer_revenue_aggregation(self):

        customer_data = (
            self.model.prepare_customer_data()
        )

        customer_1 = customer_data[
            customer_data["Customer_ID"] == 1
        ].iloc[0]

        self.assertEqual(
            customer_1["Revenue"],
            250
        )

        self.assertEqual(
            customer_1["Quantity"],
            5
        )


class TestSalesForecasting(unittest.TestCase):

    def setUp(self):

        self.data = pd.DataFrame({

            "Year": [
                2010, 2010, 2010, 2010,
                2010, 2010, 2010
            ],

            "Month_Number": [
                1, 2, 3, 4,
                5, 6, 7
            ],

            "Revenue": [
                1000,
                1200,
                1500,
                1800,
                2000,
                2300,
                2500
            ]
        })

        self.images_path = Path("images")
        self.reports_path = Path("reports")

        self.model = SalesForecasting(
            self.data,
            self.images_path,
            self.reports_path
        )

    def test_prepare_data(self):

        monthly_data = (
            self.model.prepare_data()
        )

        # First three rows are removed
        # because Lag_3 and Rolling_3
        # require previous observations.
        self.assertEqual(
            len(monthly_data),
            4
        )

        self.assertIn(
            "Year",
            monthly_data.columns
        )

        self.assertIn(
            "Month_Number",
            monthly_data.columns
        )

        self.assertIn(
            "Revenue",
            monthly_data.columns
        )

        self.assertIn(
            "Time",
            monthly_data.columns
        )

        self.assertIn(
            "Month_Sin",
            monthly_data.columns
        )

        self.assertIn(
            "Month_Cos",
            monthly_data.columns
        )

        self.assertIn(
            "Lag_1",
            monthly_data.columns
        )

        self.assertIn(
            "Lag_3",
            monthly_data.columns
        )

        self.assertIn(
            "Rolling_3",
            monthly_data.columns
        )

    def test_time_index(self):

        monthly_data = (
            self.model.prepare_data()
        )

        self.assertEqual(
            monthly_data["Time"].tolist(),
            [3, 4, 5, 6]
        )


if __name__ == "__main__":
    unittest.main()