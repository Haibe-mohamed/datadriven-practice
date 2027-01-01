SELECT
    EXTRACT(HOUR FROM log_timestamp) AS hour_of_day,
    AVG(response_time_ms) AS average_response_time
FROM server_logs
GROUP BY EXTRACT(HOUR FROM log_timestamp)
ORDER BY hour_of_day ASC;
