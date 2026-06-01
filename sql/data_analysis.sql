SELECT priority, COUNT(*) AS total
FROM support_analytics.support_analytics.customer_support_tickets_200k
GROUP BY priority;

SELECT AVG(customer_satisfaction_score)
FROM support_analytics.customer_support_tickets_200k;


-- Advanced Queries:

-- Tickets Open More Than 7 Days
SELECT ticket_id,
       priority,
       ticket_created_date
FROM support_analytics.customer_support_tickets_200k
WHERE status = 'Open'
AND DATEDIFF(CURDATE(), ticket_created_date) > 7;

-- Rank Products by Support Tickets
SELECT product,
       COUNT(*) AS total_tickets,
       RANK() OVER (ORDER BY COUNT(*) DESC) AS product_rank
FROM support_analytics.customer_support_tickets_200k
GROUP BY product;