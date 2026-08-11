-- =====================================================
-- AI-Powered Product Analytics Platform
-- Create Sales Table
-- =====================================================

USE ai_product_analytics;

DROP TABLE IF EXISTS sales;

CREATE TABLE sales
(
    Invoice VARCHAR(20),

    StockCode VARCHAR(30),

    Description VARCHAR(255),

    Quantity INT,

    InvoiceDate DATETIME,

    Price DECIMAL(10,2),

    Customer_ID INT,

    Country VARCHAR(100),

    Review_Score FLOAT,

    Review_Title VARCHAR(255),

    Review_Text TEXT,

    Revenue DECIMAL(12,2),

    Year INT,

    Month_Number INT,

    Month VARCHAR(20),

    Quarter VARCHAR(5),

    Day VARCHAR(20),

    Weekend BOOLEAN,

    Customer_Type VARCHAR(20),

    Season VARCHAR(20),

    Invoice_Total DECIMAL(12,2)
);