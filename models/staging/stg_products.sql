MODEL (
    name staging.stg_products,
    kind FULL
);

SELECT
    product_id,
    name,
    category,
    price::FLOAT AS price
FROM raw_products