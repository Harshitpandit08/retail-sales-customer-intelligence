-- Run against a sales table containing the cleaned columns from analytics.py.
SELECT region, SUM(revenue) AS revenue, SUM(profit) AS profit FROM sales GROUP BY region ORDER BY revenue DESC;
SELECT category, SUM(revenue) AS revenue, 100.0*SUM(profit)/NULLIF(SUM(revenue),0) AS margin FROM sales GROUP BY category;
SELECT strftime('%Y-%m',date) AS month, SUM(revenue) AS revenue FROM sales GROUP BY month ORDER BY month;
SELECT customer_id, COUNT(DISTINCT order_id) AS orders, SUM(revenue) AS revenue FROM sales GROUP BY customer_id ORDER BY revenue DESC LIMIT 10;
