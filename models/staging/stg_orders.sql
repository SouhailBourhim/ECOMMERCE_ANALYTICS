MODEL (
    name staging.stg_orders,
    kind FULL
);

SELECT
    order_id,
    customer_id,
    product_id,
    quantity,
    order_date::TIMESTAMP AS order_date,
    status
FROM raw_orders