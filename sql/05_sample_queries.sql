-- =====================================================
-- AI-Powered Product Analytics Platform
-- Sample Business Queries
-- =====================================================

USE ai_product_analytics;

-- ==========================================
-- Total Revenue
-- ==========================================

SELECT *
FROM vw_total_revenue;

-- ==========================================
-- Monthly Revenue
-- ==========================================

SELECT *
FROM vw_monthly_sales
ORDER BY Year, Month;

-- ==========================================
-- Revenue by Country
-- ==========================================

SELECT *
FROM vw_country_sales
ORDER BY Revenue DESC;

-- ==========================================
-- Top 10 Products
-- ==========================================

SELECT *
FROM vw_top_products
LIMIT 10;

-- ==========================================
-- Top 10 Customers
-- ==========================================

SELECT *
FROM vw_top_customers
LIMIT 10;

-- ==========================================
-- Weekend vs Weekday Sales
-- ==========================================

SELECT *
FROM vw_weekend_sales;

-- ==========================================
-- Seasonal Revenue
-- ==========================================

SELECT *
FROM vw_season_sales;