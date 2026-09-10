select
    invoice,
    customer_id,
    stock_code,
    invoice_date::date as order_date,
    quantity,
    price,
    total_amount
from {{ ref('stg_transactions') }}