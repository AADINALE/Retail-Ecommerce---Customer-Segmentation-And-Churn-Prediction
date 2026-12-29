
-- 1. Overall Business Summary
SELECT 
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT "InvoiceNo") AS total_orders,
    COUNT(DISTINCT "CustomerID") AS total_customers,
    ROUND(SUM("TotalPrice")::numeric, 2) AS total_revenue
FROM transactions;

-- 2. Customer Segment Performance & Churn Rate
SELECT 
    "Cluster",
    COUNT(*) AS customer_count,
    ROUND(AVG("Recency")::numeric, 1) AS avg_recency_days,
    ROUND(AVG("Frequency")::numeric, 1) AS avg_orders,
    ROUND(SUM("Monetary")::numeric, 2) AS segment_revenue,
    ROUND(AVG("Churn")::numeric * 100, 1) AS churn_rate_pct
FROM customer_segments
GROUP BY "Cluster"
ORDER BY segment_revenue DESC;

-- 3. Top 10 High-Risk VIP Customers for Retention Campaign
SELECT 
    "CustomerID",
    "Cluster",
    "Frequency",
    ROUND("Monetary"::numeric, 2) AS total_spent,
    "Churn_Probability"
FROM customer_segments
WHERE "Churn_Probability" > 0.70
ORDER BY "Monetary" DESC
LIMIT 10;

