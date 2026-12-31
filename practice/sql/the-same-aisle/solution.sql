SELECT
    t.user_id,
    COUNT(*) AS purchase_count
FROM transactions t
JOIN products p
    ON t.product_id = p.product_id
WHERE p.category = 'Electronics'
GROUP BY t.user_id
ORDER BY purchase_count DESC
LIMIT 3;
