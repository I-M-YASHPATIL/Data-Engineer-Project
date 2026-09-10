with ranked as (
    select
        stock_code,
        description,
        row_number() over (partition by stock_code order by description) as rn
    from {{ ref('stg_transactions') }}
)

select
    stock_code,
    description
from ranked
where rn = 1