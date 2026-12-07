-- Company Size Performance Analysis

SELECT
    l.company_size,

    COUNT(DISTINCT l.lead_id) AS total_leads,

    COUNT(DISTINCT l.lead_id) FILTER (
        WHERE l.lead_status = 'Converted'
    ) AS converted_leads,

    ROUND(
        COUNT(DISTINCT l.lead_id) FILTER (
            WHERE l.lead_status = 'Converted'
        ) * 100.0
        / NULLIF(COUNT(DISTINCT l.lead_id), 0),
        2
    ) AS conversion_rate_percent,

    COUNT(DISTINCT s.sale_id) AS total_sales,

    COALESCE(SUM(s.deal_value), 0) AS total_revenue,

    ROUND(
        AVG(s.deal_value),
        2
    ) AS average_deal_value

FROM leads AS l

LEFT JOIN sales AS s
    ON l.lead_id = s.lead_id

GROUP BY l.company_size

ORDER BY total_revenue DESC;
