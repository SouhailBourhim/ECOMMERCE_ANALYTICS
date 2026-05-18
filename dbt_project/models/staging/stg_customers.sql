-- Staging layer: Clean and standardize customer data
select
    customer_id,
    email,
    created_at
from {{ source('raw', 'customers') }}
