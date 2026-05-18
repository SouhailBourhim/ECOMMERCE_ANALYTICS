MODEL (
    name marts.fct_orders,
    kind FULL
);

SELECT
    o.order_id,
    o.customer_id,
    o.product_id,
    o.quantity,
    o.order_date,
    o.status,
    p.price,
    ROUND(o.quantity * p.price, 2) AS revenue
FROM staging.stg_orders o
LEFT JOIN staging.stg_products p ON o.product_id = p.product_id