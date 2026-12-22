import csv
from pathlib import Path
with Path(__file__).with_name('orders.csv').open(encoding='utf-8') as f:
    print(sum(int(r['amount']) for r in csv.DictReader(f) if r['status']=='paid'))
