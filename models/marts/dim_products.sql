MODEL (
    name marts.dim_products,
    kind FULL
);

SELECT
    product_id,
    name,
    category,
    price
FROM staging.stg_products