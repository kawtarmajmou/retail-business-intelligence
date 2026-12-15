-- Monthly KPIs
SELECT o.order_month,
       COUNT(*) AS orders,
       SUM(o.quantity * p.unit_price * (1 - o.discount_rate)) AS revenue,
       AVG(o.quantity * p.unit_price * (1 - o.discount_rate)) AS avg_order_value
FROM orders o JOIN products p ON p.product_id = o.product_id
GROUP BY o.order_month ORDER BY o.order_month;

-- Category performance and margin
SELECT p.category,
       SUM(o.quantity) AS units,
       SUM(o.quantity * p.unit_price * (1 - o.discount_rate)) AS revenue,
       SUM(o.quantity * (p.unit_price * (1 - o.discount_rate) - p.unit_cost)) AS margin
FROM orders o JOIN products p ON p.product_id = o.product_id
GROUP BY p.category ORDER BY revenue DESC;

-- Customer segment value
SELECT c.segment,
       COUNT(DISTINCT c.customer_id) AS customers,
       COUNT(*) AS orders,
       SUM(o.quantity * p.unit_price * (1 - o.discount_rate)) AS revenue
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
JOIN products p ON p.product_id = o.product_id
GROUP BY c.segment ORDER BY revenue DESC;

-- Regional performance
SELECT c.region,
       COUNT(*) AS orders,
       SUM(o.quantity * p.unit_price * (1 - o.discount_rate)) AS revenue,
       AVG(o.discount_rate) AS avg_discount
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
JOIN products p ON p.product_id = o.product_id
GROUP BY c.region ORDER BY revenue DESC;

-- Repeat customers
SELECT COUNT(*) AS repeat_customers
FROM (SELECT customer_id FROM orders GROUP BY customer_id HAVING COUNT(*) > 1);
