SELECT DISTINCT region
FROM orders
WHERE LOWER(TRIM(status)) IN ('shipped', 'completed')
  AND region IS NOT NULL
  AND TRIM(region) <> ''
  AND profit > 1200;
