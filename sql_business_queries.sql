-- TASK 2 SQL BUSINESS QUESTIONS

-- 1. Top 5 Products by Revenue
SELECT Product,
       SUM(Purchase_Amount) AS Total_Revenue
FROM cleaned_sales_data
GROUP BY Product
ORDER BY Total_Revenue DESC
LIMIT 5;

-- 2. Revenue by Gender
SELECT Gender,
       SUM(Purchase_Amount) AS Revenue_By_Gender
FROM cleaned_sales_data
GROUP BY Gender;

-- 3. Average Purchase Amount
SELECT AVG(Purchase_Amount) AS Avg_Purchase
FROM cleaned_sales_data;

-- 4. Customer Count by Age Group
SELECT Age_Group,
       COUNT(Customer_ID) AS Total_Customers
FROM cleaned_sales_data
GROUP BY Age_Group;

-- 5. Monthly Revenue Trend
SELECT strftime('%Y-%m', Purchase_Date) AS Month,
       SUM(Purchase_Amount) AS Monthly_Revenue
FROM cleaned_sales_data
GROUP BY Month
ORDER BY Month;
