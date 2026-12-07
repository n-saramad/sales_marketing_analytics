-- Response Time vs. Conversion Rate Analysis

WITH lead_response_groups AS (
    SELECT
        l.lead_id,
        l.lead_status,
        l.response_time_hours,
        s.deal_value,

        CASE
            WHEN l.response_time_hours < 2 THEN 'Under 2 hours'
            WHEN l.response_time_hours < 6 THEN '2-6 hours'
            WHEN l.response_time_hours < 24 THEN '6-24 hours'
            ELSE '24+ hours'
        END AS response_time_group,

        CASE
            WHEN l.response_time_hours < 2 THEN 1
            WHEN l.response_time_hours < 6 THEN 2
            WHEN l.response_time_hours < 24 THEN 3
            ELSE 4
        END AS response_time_sort_order

    FROM leads AS l
    LEFT JOIN sales AS s
        ON l.lead_id = s.lead_id
)

SELECT
    response_time_group,

    COUNT(DISTINCT lead_id) AS total_leads,

    COUNT(DISTINCT lead_id) FILTER (
        WHERE lead_status = 'Converted'
    ) AS converted_leads,

    ROUND(
        COUNT(DISTINCT lead_id) FILTER (
            WHERE lead_status = 'Converted'
        ) * 100.0
        / NULLIF(COUNT(DISTINCT lead_id), 0),
        2
    ) AS conversion_rate_percent,

    ROUND(AVG(deal_value), 2) AS average_deal_value

FROM lead_response_groups

GROUP BY
    response_time_group,
    response_time_sort_order

ORDER BY response_time_sort_order;
