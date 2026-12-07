-- Campaign Performance Analysis

SELECT
    c.campaign_id,
    c.campaign_name,
    c.channel,
    c.campaign_spend,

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
        c.campaign_spend / NULLIF(COUNT(DISTINCT l.lead_id), 0),
        2
    ) AS cost_per_lead,

    ROUND(
        c.campaign_spend / NULLIF(COUNT(DISTINCT s.sale_id), 0),
        2
    ) AS cost_per_conversion,

    ROUND(
        SUM(s.deal_value) / NULLIF(c.campaign_spend, 0),
        2
    ) AS revenue_to_spend_ratio

FROM campaigns AS c

LEFT JOIN leads AS l
    ON c.campaign_id = l.campaign_id

LEFT JOIN sales AS s
    ON l.lead_id = s.lead_id

GROUP BY
    c.campaign_id,
    c.campaign_name,
    c.channel,
    c.campaign_spend

ORDER BY total_revenue DESC;
