with source as (
    select * from {{ source('bronze', 'raw_transactions') }}
),

cleaned as (
    select
        invoice,
        stock_code,
        description,
        quantity,
        invoice_date,
        price,
        nullif(trim(customer_id::text), '') as customer_id,
        country
    from source
)

select
    invoice,
    stock_code,
    description,
    quantity,
    invoice_date::timestamp as invoice_date,
    price,
    customer_id::int as customer_id,
    country,
    quantity * price as total_amount
from cleaned
where
    customer_id is not null
    and quantity > 0
    and price > 0
    and invoice not like 'C%'