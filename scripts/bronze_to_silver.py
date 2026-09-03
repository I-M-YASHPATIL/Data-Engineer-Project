import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql://ecommerce_user:ecommerce_pass@localhost:5433/ecommerce_dw")

df = pd.read_sql('SELECT * FROM bronze.raw_transactions', engine)
df.columns = df.columns.str.strip()

initial_count = len(df)

df = df.rename(columns={
    'Invoice': 'invoice',
    'StockCode': 'stock_code',
    'Description': 'description',
    'Quantity': 'quantity',
    'InvoiceDate': 'invoice_date',
    'Price': 'price',
    'Customer ID': 'customer_id',
    'Country': 'country'
})

df['customer_id'] = df['customer_id'].astype(str).str.strip()
df['customer_id'] = df['customer_id'].replace('', pd.NA)
df['customer_id'] = df['customer_id'].replace('nan', pd.NA)
df = df.dropna(subset=['customer_id'])

df = df.drop_duplicates()

df = df[~df['invoice'].astype(str).str.startswith('C')]

df = df[(df['quantity'] > 0) & (df['price'] > 0)]

df['invoice_date'] = pd.to_datetime(df['invoice_date'], format='mixed')
df['customer_id'] = df['customer_id'].astype(int)

df['total_amount'] = df['quantity'] * df['price']

final_count = len(df)

df.to_sql('transactions', engine, schema='silver', if_exists='replace', index=False)

print(f"Bronze rows: {initial_count}")
print(f"Silver rows: {final_count}")
print(f"Dropped: {initial_count - final_count} rows ({(initial_count - final_count) / initial_count * 100:.1f}%)")