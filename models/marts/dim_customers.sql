MODEL (
    name marts.dim_customers,
    kind FULL
);

SELECT
    customer_id,
    name,
    city,
    segment,
    created_at
FROM staging.stg_customers