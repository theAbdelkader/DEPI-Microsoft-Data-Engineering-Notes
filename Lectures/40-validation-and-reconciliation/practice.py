from pathlib import Path
data = Path(__file__).resolve().parents[2] / 'data'
import csv
with (data / 'orders.csv').open(encoding='utf-8', newline='') as f:
    orders = list(csv.DictReader(f))
from collections import Counter
src = Counter(r['id'] for r in orders)
bad = orders[:-1] + [orders[1]]
dst = Counter(r['id'] for r in bad)
print('missing',src-dst,'extra',dst-src)
assert len(bad)==len(orders) and dst!=src
