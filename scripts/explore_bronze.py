import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql://ecommerce_user:ecommerce_pass@localhost:5433/ecommerce_dw")

df = pd.read_sql('SELECT * FROM bronze.raw_transactions', engine)
df.columns = df.columns.str.strip()

print("Exact column names:", [repr(c) for c in df.columns])
print("Shape:", df.shape)
print("\nNull counts:\n", df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())
print("\nData types:\n", df.dtypes)
print("\nNegative quantities (returns?):", (df['Quantity'] < 0).sum())
print("\nNegative/zero prices:", (df['Price'] <= 0).sum())
print("\nSample invoice numbers (check for 'C' prefix = cancelled):")
print(df[df['Invoice'].astype(str).str.startswith('C')].shape[0])