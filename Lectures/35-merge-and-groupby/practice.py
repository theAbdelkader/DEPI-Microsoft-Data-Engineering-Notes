from pathlib import Path
data = Path(__file__).resolve().parents[2] / 'data'
import pandas as pd
df = pd.read_csv(data / 'orders.csv', dtype={'amount': 'Int64'})
cities = pd.read_csv(data/'customers.csv').rename(columns={'id':'customer_id'})
joined = df.loc[df.status.eq('paid')].merge(cities, on='customer_id',
    how='left', validate='many_to_one', indicator=True)
assert joined['_merge'].eq('both').all()
totals = joined.groupby('city',dropna=False).amount.sum()
print(totals)
assert totals.to_dict()=={'Cairo':200,'Giza':80}
