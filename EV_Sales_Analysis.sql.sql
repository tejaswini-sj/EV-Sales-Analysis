
CREATE DATABASE ev_sales;

USE ev_sales;

ALTER TABLE `iea-ev-dataev saleshistoricalcars`
RENAME TO ev_sales_data;


SHOW TABLES;

SELECT *
FROM ev_sales_data
LIMIT 10;

SELECT COUNT(*) AS Total_Rows
FROM ev_sales_data;
DESCRIBE ev_sales_data;

SELECT *
FROM ev_sales_data
WHERE year >= 2020;
SELECT *
FROM ev_sales_data
WHERE value > 10000;
SELECT *
FROM ev_sales_data
WHERE category = 'Cars';

SELECT *
FROM ev_sales_data
ORDER BY value DESC
LIMIT 10;

SELECT *
FROM ev_sales_data
ORDER BY value ASC
LIMIT 10;

SELECT AVG(value) AS Average_Sales
FROM ev_sales_data;

SELECT MAX(value) AS Maximum_Sales
FROM ev_sales_data;

SELECT MIN(value) AS Minimum_Sales
FROM ev_sales_data;

SELECT 
    year,
    SUM(value) AS Total_Sales
FROM ev_sales_data
GROUP BY year
ORDER BY year;

SELECT
    region,
    SUM(value) AS Total_Sales
FROM ev_sales_data
GROUP BY region
ORDER BY Total_Sales DESC;
SELECT
    region,
    SUM(value) AS Total_Sales
FROM ev_sales_data
GROUP BY region
ORDER BY Total_Sales DESC
LIMIT 10;

SELECT
    powertrain,
    SUM(value) AS Total_Sales
FROM ev_sales_data
GROUP BY powertrain
ORDER BY Total_Sales DESC;

SELECT
    category,
    SUM(value) AS Total_Sales
FROM ev_sales_data
GROUP BY category
ORDER BY Total_Sales DESC;

SELECT
    year,
    COUNT(*) AS Total_Records
FROM ev_sales_data
GROUP BY year
ORDER BY year;


SELECT
    parameter,
    SUM(value) AS Total_Sales
FROM ev_sales_data
GROUP BY parameter
ORDER BY Total_Sales DESC;

SELECT
    unit,
    SUM(value) AS Total_Value
FROM ev_sales_data
GROUP BY unit
ORDER BY Total_Value DESC;
SELECT
    year,
    SUM(value) AS Total_Sales
FROM ev_sales_data
GROUP BY year
ORDER BY Total_Sales DESC
LIMIT 1;

SELECT
    year,
    SUM(value) AS Total_Sales
FROM ev_sales_data
GROUP BY year
ORDER BY Total_Sales ASC
LIMIT 1;

SELECT
    powertrain,
    SUM(value) AS Total_Sales
FROM ev_sales_data
GROUP BY powertrain
ORDER BY Total_Sales DESC
LIMIT 5;

SELECT
    region,
    powertrain,
    SUM(value) AS Total_Sales
FROM ev_sales_data
GROUP BY region, powertrain
ORDER BY Total_Sales DESC;



-- ADVANCED SQL FUNCTIONS

SELECT
    region,
    value,
    CASE
        WHEN value >= 10000 THEN 'High Sales'
        WHEN value >= 5000 THEN 'Medium Sales'
        ELSE 'Low Sales'
    END AS Sales_Category
FROM ev_sales_data;

SELECT
    region,
    SUM(value) AS Total_Sales
FROM ev_sales_data
GROUP BY region
HAVING SUM(value) =
(
    SELECT MAX(Total_Sales)
    FROM
    (
        SELECT SUM(value) AS Total_Sales
        FROM ev_sales_data
        GROUP BY region
    ) AS Region_Sales
);

SELECT
    region,
    SUM(value) AS Total_Sales,
    RANK() OVER(
        ORDER BY SUM(value) DESC
    ) AS Sales_Rank
FROM ev_sales_data
GROUP BY region;

SELECT *
FROM
(
    SELECT
        *,
        ROW_NUMBER() OVER(
            ORDER BY value DESC
        ) AS Row_Num
    FROM ev_sales_data
) AS Ranked_Data
WHERE Row_Num <= 10;

SELECT
    year,
    SUM(value) AS Total_Sales,
    LAG(SUM(value)) OVER(
        ORDER BY year
    ) AS Previous_Year_Sales
FROM ev_sales_data
GROUP BY year;

CREATE VIEW ev_sales_summary AS
SELECT
    year,
    region,
    powertrain,
    SUM(value) AS Total_Sales
FROM ev_sales_data
GROUP BY
    year,
    region,
    powertrain;