# ML Product Analytics & Sales Forecasting

An end-to-end **retail analytics and machine learning project** that transforms transactional retail data into actionable business insights through exploratory data analysis, SQL analytics, customer segmentation, sales prediction, revenue forecasting, and Power BI visualization.

The project combines **Python, SQL, MySQL, Scikit-learn, machine learning, data visualization, automated testing, and Power BI** to build a complete retail analytics workflow from raw transaction data to business intelligence and predictive analytics.

---

## Project Overview

Retail businesses generate large volumes of transactional data containing information about invoices, products, customers, quantities, prices, dates, and countries.

This project transforms that raw transactional data into structured analytical information that can be used to understand:

- Revenue performance
- Sales trends
- Customer purchasing behavior
- Customer value
- Product performance
- Geographic sales
- Seasonal sales patterns
- Customer segments
- Invoice-level sales predictions
- Future monthly revenue

The project follows an end-to-end workflow covering data preparation, feature engineering, SQL analytics, exploratory data analysis, machine learning, model evaluation, reporting, automated testing, and business intelligence.

### What the Project Does

- Cleans and preprocesses retail transaction data
- Performs exploratory data analysis using Python
- Calculates revenue and other business metrics
- Analyzes monthly and quarterly revenue
- Identifies high-performing customers
- Analyzes customer purchasing behavior
- Identifies top-performing products
- Analyzes sales by country
- Analyzes monthly and seasonal sales patterns
- Performs customer segmentation using K-Means clustering
- Predicts invoice-level sales outcomes using Random Forest Regression
- Forecasts monthly revenue for the next 12 months
- Evaluates machine learning models using regression metrics
- Generates structured analytical reports
- Generates business and machine learning visualizations
- Stores and analyzes data using MySQL and SQL
- Provides an interactive Power BI dashboard
- Includes automated unit tests for core machine learning components

---

# Business Objectives

The project was developed to demonstrate how retail transaction data can be transformed into useful information for business decision-making.

The main objectives are to:

- Understand historical retail sales and revenue performance
- Identify high-value customers
- Understand customer purchasing patterns
- Identify high-performing products
- Analyze sales performance across countries
- Identify monthly and seasonal sales patterns
- Segment customers according to purchasing behavior
- Predict invoice-level sales outcomes
- Forecast future monthly revenue
- Evaluate the performance of machine learning models
- Present analytical results through an interactive Power BI dashboard

---

# Project Workflow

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
          +-----------------------------+
          |                             |
          v                             v
    MySQL Database               Python Analytics
          |                             |
          v                             v
    SQL Analytics              Exploratory Data Analysis
                                      |
                     +----------------+----------------+
                     |                |                |
                     v                v                v
                Revenue          Customer          Product
                Analysis         Analysis          Analysis
                     |                |                |
                     +----------------+----------------+
                                      |
                                      v
                               Sales Analysis
                                      |
                                      v
                            Customer Segmentation
                                K-Means Clustering
                                      |
                                      v
                             Machine Learning
                                      |
                       +--------------+--------------+
                       |                             |
                       v                             v
                Sales Prediction              Revenue Forecasting
                Random Forest                 Random Forest
                       |                             |
                       +--------------+--------------+
                                      |
                                      v
                              Model Evaluation
                                      |
                                      v
                            Reports & Visualizations
                                      |
                                      v
                             Power BI Dashboard
                                      |
                                      v
                              Business Insights