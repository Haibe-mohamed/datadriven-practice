SELECT
    ABS(
        (SELECT MAX(metric_value)
         FROM employee_metrics
         WHERE metric_name = 'training_hours'
         AND fiscal_year = 2026)
        -
        (SELECT MAX(metric_value)
         FROM employee_metrics
         WHERE metric_name = 'training_hours'
         AND fiscal_year = 2025)
    ) AS difference_in_training_hours;
