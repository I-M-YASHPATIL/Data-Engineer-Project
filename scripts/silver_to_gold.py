import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql://ecommerce_user:ecommerce_pass@localhost:5432/ecommerce_dw")

df = pd.read_sql('SELECT * FROM silver.transactions', engine)

# --- dim_customers ---
dim_customers = df[['customer_id', 'country']].drop_duplicates(subset=['customer_id']).reset_index(drop=True)
dim_customers.to_sql('dim_customers', engine, schema='gold', if_exists='replace', index=False)
print(f"dim_customers: {len(dim_customers)} rows")

# --- dim_products ---
dim_products = df[['stock_code', 'description']].drop_duplicates(subset=['stock_code']).reset_index(drop=True)
dim_products.to_sql('dim_products', engine, schema='gold', if_exists='replace', index=False)
print(f"dim_products: {len(dim_products)} rows")

# --- dim_date ---
dates = pd.DataFrame({'full_date': df['invoice_date'].dt.date.unique()})
dates['full_date'] = pd.to_datetime(dates['full_date'])
dates['year'] = dates['full_date'].dt.year
dates['month'] = dates['full_date'].dt.month
dates['day'] = dates['full_date'].dt.day
dates['weekday'] = dates['full_date'].dt.day_name()
dates = dates.sort_values('full_date').reset_index(drop=True)
dates.to_sql('dim_date', engine, schema='gold', if_exists='replace', index=False)
print(f"dim_date: {len(dates)} rows")

# --- fact_orders ---
fact_orders = df[[
    'invoice', 'customer_id', 'stock_code', 'invoice_date',
    'quantity', 'price', 'total_amount'
]].copy()
fact_orders['order_date'] = fact_orders['invoice_date'].dt.date
fact_orders['order_date'] = pd.to_datetime(fact_orders['order_date'])

fact_orders.to_sql('fact_orders', engine, schema='gold', if_exists='replace', index=False)
print(f"fact_orders: {len(fact_orders)} rows")