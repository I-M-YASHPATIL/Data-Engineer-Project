select distinct
    invoice_date::date as full_date,
    extract(year from invoice_date) as year,
    extract(month from invoice_date) as month,
    extract(day from invoice_date) as day,
    to_char(invoice_date, 'Day') as weekday
from {{ ref('stg_transactions') }}