import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql://ecommerce_user:ecommerce_pass@localhost:5433/ecommerce_dw")

df = pd.read_csv(
    'data/raw/online_retail.csv',
    encoding='ISO-8859-1',
    engine='python',
    on_bad_lines='warn'
)

df.to_sql('raw_transactions', engine, schema='bronze', if_exists='replace', index=False)

print("Loaded", len(df), "rows into bronze.raw_transactions")