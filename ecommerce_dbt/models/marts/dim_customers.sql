with ranked as (
    select
        customer_id,
        country,
        row_number() over (partition by customer_id order by country) as rn
    from {{ ref('stg_transactions') }}
)

select
    customer_id,
    country
from ranked
where rn = 1