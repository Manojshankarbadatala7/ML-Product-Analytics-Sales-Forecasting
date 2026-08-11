# ML Product Analytics & Sales Forecasting

An end-to-end retail analytics and machine learning project built to analyze customer behavior, product performance, sales trends, and revenue patterns using the Online Retail II dataset.

The project combines **Python, SQL, MySQL, Machine Learning, and Power BI** to transform raw retail transactions into structured business insights, customer segments, sales predictions, and future revenue forecasts.

---

## Project Overview

Retail businesses generate large volumes of transactional data, but raw transaction records alone do not provide clear business insights.

This project develops a complete analytics pipeline that processes retail transaction data and answers important business questions related to:

- Revenue performance
- Customer purchasing behavior
- Product performance
- Geographic sales
- Seasonal sales patterns
- Customer value segmentation
- Invoice-level sales prediction
- Future monthly revenue forecasting

The project includes data preprocessing, feature engineering, SQL analytics, exploratory data analysis, machine learning, model evaluation, automated testing, and an interactive Power BI dashboard.

---

## Business Objectives

The main objectives of this project are to:

- Analyze historical retail sales and revenue trends
- Identify high-performing customers and products
- Understand customer purchasing behavior
- Analyze sales performance across countries
- Identify seasonal and monthly sales patterns
- Segment customers based on purchasing behavior
- Predict invoice-level sales outcomes
- Forecast future monthly revenue
- Evaluate machine learning model performance
- Present business insights through an interactive Power BI dashboard

---

## Project Workflow

```text
Online Retail II Dataset
          |
          v
Data Understanding
          |
          v
Data Cleaning & Preprocessing
          |
          v
Feature Engineering
          |
          v
Processed Retail Dataset
          |
          +----------------------+
          |                      |
          v                      v
     MySQL Database         Python Analytics
          |                      |
          v                      v
    SQL Analytics             EDA
                                 |
                +----------------+----------------+
                |                                 |
                v                                 v
      Customer Segmentation              Product & Sales Analysis
          K-Means Clustering
                |
                v
        Customer Value Groups
                |
                +----------------+
                                 |
                                 v
                      Machine Learning Models
                                 |
                    +------------+------------+
                    |                         |
                    v                         v
             Sales Prediction         Revenue Forecasting
             Random Forest            Random Forest
                    |                         |
                    +------------+------------+
                                 |
                                 v
                         Model Evaluation
                                 |
                                 v
                         Power BI Dashboard
                                 |
                                 v
                          Business Insights