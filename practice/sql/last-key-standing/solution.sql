WITH ranked_tokens AS (
    SELECT
        token_id,
        owner_id,
        scope,
        status,
        issued,
        expires,
        last_used,
        requests,
        ROW_NUMBER() OVER (
            PARTITION BY owner_id
            ORDER BY last_used DESC, token_id DESC
        ) AS rn
    FROM api_tokens
)

SELECT *
FROM ranked_tokens
WHERE rn = 1
ORDER BY owner_id;
