-- 1. Marketing performance by channel
-- Measures leads, conversions, revenue, CPL, cost per conversion, and ROAS.

WITH lead_metrics AS (
    SELECT
        channel,
        COUNT(*) AS total_leads,
        COUNT(*) FILTER (
            WHERE lead_status = 'Converted'
        ) AS converted_leads
    FROM leads
    GROUP BY channel
),

sales_metrics AS (
    SELECT
        l.channel,
        COUNT(s.sale_id) AS total_sales,
        COALESCE(SUM(s.deal_value), 0) AS total_revenue
    FROM leads AS l
    LEFT JOIN sales AS s
        ON l.lead_id = s.lead_id
    GROUP BY l.channel
),

campaign_spend AS (
    SELECT
        channel,
        SUM(campaign_spend) AS total_spend
    FROM campaigns
    GROUP BY channel
)

SELECT
    lm.channel,
    lm.total_leads,
    lm.converted_leads,
    sm.total_sales,
    cs.total_spend,
    sm.total_revenue,

    ROUND(
        cs.total_spend / NULLIF(lm.total_leads, 0),
        2
    ) AS cost_per_lead,

    ROUND(
        cs.total_spend / NULLIF(sm.total_sales, 0),
        2
    ) AS cost_per_conversion,

    ROUND(
        sm.total_revenue / NULLIF(cs.total_spend, 0),
        2
    ) AS return_on_ad_spend

FROM lead_metrics AS lm
LEFT JOIN sales_metrics AS sm
    ON lm.channel = sm.channel
LEFT JOIN campaign_spend AS cs
    ON lm.channel = cs.channel
ORDER BY sm.total_revenue DESC;
