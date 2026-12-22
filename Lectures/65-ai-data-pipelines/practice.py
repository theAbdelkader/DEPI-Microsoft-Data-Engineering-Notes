from pathlib import Path
data = Path(__file__).resolve().parents[2] / 'data'
import csv
with (data / 'orders.csv').open(encoding='utf-8', newline='') as f:
    orders = list(csv.DictReader(f))
current = next(r for r in orders if r['id']=='105')
history = [r for r in orders if r['customer_id']==current['customer_id']
           and r['day'] < current['day'] and r['status']=='paid']
# This fixture covers only three days.
print(sum(int(r['amount']) for r in history))
assert len(history)==1
