-- =====================================================
-- AI-Powered Product Analytics Platform
-- Business Views
-- =====================================================

USE ai_product_analytics;

-- =====================================================
-- Total Revenue
-- =====================================================

DROP VIEW IF EXISTS vw_total_revenue;

CREATE VIEW vw_total_revenue AS
SELECT
    ROUND(SUM(Revenue),2) AS TotalRevenue
FROM sales;

-- =====================================================
-- Monthly Sales
-- =====================================================

DROP VIEW IF EXISTS vw_monthly_sales;

CREATE VIEW vw_monthly_sales AS
SELECT
    Year,
    Month,
    SUM(Revenue) AS Revenue
FROM sales
GROUP BY
    Year,
    Month;

-- =====================================================
-- Country Sales
-- =====================================================

DROP VIEW IF EXISTS vw_country_sales;

CREATE VIEW vw_country_sales AS
SELECT
    Country,
    SUM(Revenue) AS Revenue
FROM sales
GROUP BY Country;

-- =====================================================
-- Top Products
-- =====================================================

DROP VIEW IF EXISTS vw_top_products;

CREATE VIEW vw_top_products AS
SELECT
    Description,
    SUM(Revenue) AS Revenue
FROM sales
GROUP BY Description
ORDER BY Revenue DESC;

-- =====================================================
-- Top Customers
-- =====================================================

DROP VIEW IF EXISTS vw_top_customers;

CREATE VIEW vw_top_customers AS
SELECT
    Customer_ID,
    SUM(Revenue) AS Revenue
FROM sales
GROUP BY Customer_ID
ORDER BY Revenue DESC;

-- =====================================================
-- Weekend Sales
-- =====================================================

DROP VIEW IF EXISTS vw_weekend_sales;

CREATE VIEW vw_weekend_sales AS
SELECT
    Weekend,
    SUM(Revenue) AS Revenue
FROM sales
GROUP BY Weekend;

-- =====================================================
-- Seasonal Sales
-- =====================================================

DROP VIEW IF EXISTS vw_season_sales;

CREATE VIEW vw_season_sales AS
SELECT
    Season,
    SUM(Revenue) AS Revenue
FROM sales
GROUP BY Season;