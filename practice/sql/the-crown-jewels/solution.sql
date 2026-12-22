SELECT
    p.product_name,
    SUM(t.total_amount) AS total_revenue
FROM products p
JOIN transactions t
    ON p.product_id = t.product_id
GROUP BY
    p.product_id,
    p.product_name
ORDER BY
    total_revenue DESC
LIMIT 5;
