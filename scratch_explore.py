import pandas as pd
df = pd.read_csv('data/raw/online_retail.csv', encoding='ISO-8859-1')
print(df.shape)
print(df.columns.tolist())
print(df.isnull().sum())