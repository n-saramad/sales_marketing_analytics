-- Sales representative performance analysis

SELECT
    l.sales_rep,

    COUNT(DISTINCT l.lead_id) AS total_leads,

    COUNT(DISTINCT l.lead_id) FILTER (
        WHERE l.lead_status = 'Converted'
    ) AS converted_leads,

    COUNT(DISTINCT s.sale_id) AS total_sales,

    ROUND(
        COUNT(DISTINCT l.lead_id) FILTER (
            WHERE l.lead_status = 'Converted'
        ) * 100.0
        / NULLIF(COUNT(DISTINCT l.lead_id), 0),
        2
    ) AS conversion_rate_percent,

    ROUND(
        AVG(l.response_time_hours),
        2
    ) AS average_response_time_hours,

    COALESCE(
        SUM(s.deal_value),
        0
    ) AS total_revenue,

    ROUND(
        AVG(s.deal_value),
        2
    ) AS average_deal_value

FROM leads AS l

LEFT JOIN sales AS s
    ON l.lead_id = s.lead_id

GROUP BY l.sales_rep

ORDER BY total_revenue DESC;
