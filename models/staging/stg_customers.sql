MODEL (
    name staging.stg_customers,
    kind FULL
);

SELECT
    customer_id,
    name,
    city,
    segment,
    created_at::TIMESTAMP AS created_at
FROM raw_customers