-- ============================================================
-- SALES & MARKETING ANALYTICS
-- SQL DATA QUALITY CHECKS
-- File: sql/data_quality_checks.sql
-- ============================================================


-- CHECK 1: Find duplicate lead IDs
-- Expected result: 0 rows

SELECT
    lead_id,
    COUNT(*) AS record_count
FROM leads
GROUP BY lead_id
HAVING COUNT(*) > 1;


-- CHECK 2: Find converted leads without a sale
-- Expected result: 0 rows

SELECT
    l.lead_id,
    l.lead_status
FROM leads AS l
LEFT JOIN sales AS s
    ON l.lead_id = s.lead_id
WHERE l.lead_status = 'Converted'
  AND s.lead_id IS NULL;


-- CHECK 3: Find non-converted leads with a sale
-- Expected result: 0 rows

SELECT
    l.lead_id,
    l.lead_status,
    s.sale_id
FROM leads AS l
INNER JOIN sales AS s
    ON l.lead_id = s.lead_id
WHERE l.lead_status <> 'Converted';


-- CHECK 4: Find converted leads without a conversion date
-- Expected result: 0 rows

SELECT
    lead_id,
    lead_status,
    conversion_date
FROM leads
WHERE lead_status = 'Converted'
  AND conversion_date IS NULL;


-- CHECK 5: Find non-converted leads with a conversion date
-- Expected result: 0 rows

SELECT
    lead_id,
    lead_status,
    conversion_date
FROM leads
WHERE lead_status <> 'Converted'
  AND conversion_date IS NOT NULL;


-- CHECK 6: Find conversion dates before lead creation dates
-- Expected result: 0 rows

SELECT
    lead_id,
    created_date,
    conversion_date
FROM leads
WHERE conversion_date < created_date;


-- CHECK 7: Find sales closed before lead creation dates
-- Expected result: 0 rows

SELECT
    s.sale_id,
    s.lead_id,
    l.created_date,
    s.close_date
FROM sales AS s
INNER JOIN leads AS l
    ON s.lead_id = l.lead_id
WHERE s.close_date < l.created_date;


-- CHECK 8: Find differences between lead and sale sales representatives
-- Expected result: 0 rows

SELECT
    l.lead_id,
    l.sales_rep AS lead_sales_rep,
    s.sales_rep AS sale_sales_rep
FROM leads AS l
INNER JOIN sales AS s
    ON l.lead_id = s.lead_id
WHERE l.sales_rep IS DISTINCT FROM s.sales_rep;


-- CHECK 9: Find leads whose channel differs from their campaign channel
-- Expected result: 0 rows

SELECT
    l.lead_id,
    l.channel AS lead_channel,
    c.channel AS campaign_channel,
    l.campaign_id
FROM leads AS l
INNER JOIN campaigns AS c
    ON l.campaign_id = c.campaign_id
WHERE l.channel <> c.channel;


-- CHECK 10: Find campaigns without any leads
-- Informational check: results are not necessarily errors

SELECT
    c.campaign_id,
    c.campaign_name,
    c.channel
FROM campaigns AS c
LEFT JOIN leads AS l
    ON c.campaign_id = l.campaign_id
WHERE l.lead_id IS NULL;
