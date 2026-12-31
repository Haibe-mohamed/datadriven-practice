SELECT
    product_name,
    category,
    price,
    (SELECT AVG(p2.price)
     FROM products p2
     WHERE p2.category = p1.category) AS category_average
FROM products p1
WHERE price > (
    SELECT AVG(p2.price)
    FROM products p2
    WHERE p2.category = p1.category
);
