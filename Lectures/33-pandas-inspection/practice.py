from pathlib import Path
data = Path(__file__).resolve().parents[2] / 'data'
import pandas as pd
df = pd.read_csv(data / 'orders.csv', dtype={'amount': 'Int64'})
print(df.head())
print(df.isna().mean())
assert df.id.is_unique and df.shape==(5,5)
