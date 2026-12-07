-- Monthly Sales and Revenue Trends

SELECT
    DATE_TRUNC('month', s.close_date)::DATE AS sales_month,

    COUNT(s.sale_id) AS total_sales,

    SUM(s.deal_value) AS total_revenue,

    ROUND(AVG(s.deal_value), 2) AS average_deal_value

FROM sales AS s

GROUP BY DATE_TRUNC('month', s.close_date)

ORDER BY sales_month;
