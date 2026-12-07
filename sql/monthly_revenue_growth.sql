-- Monthly Revenue and Month-over-Month Growth

WITH monthly_sales AS (
    SELECT
        DATE_TRUNC('month', close_date)::DATE AS sales_month,
        COUNT(sale_id) AS total_sales,
        SUM(deal_value) AS total_revenue

    FROM sales

    GROUP BY DATE_TRUNC('month', close_date)
),

revenue_comparison AS (
    SELECT
        sales_month,
        total_sales,
        total_revenue,

        LAG(total_revenue) OVER (
            ORDER BY sales_month
        ) AS previous_month_revenue

    FROM monthly_sales
)

SELECT
    sales_month,
    total_sales,
    total_revenue,
    previous_month_revenue,

    ROUND(
        (
            (total_revenue - previous_month_revenue)
            / NULLIF(previous_month_revenue, 0)
        ) * 100,
        2
    ) AS revenue_growth_percent

FROM revenue_comparison

ORDER BY sales_month;
