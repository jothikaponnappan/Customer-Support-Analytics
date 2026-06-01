-- SLA Breach Percentage
SELECT 
    (SUM(CASE WHEN sla_breached = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*))
    AS sla_breach_percentage
FROM support_analytics.support_analytics;