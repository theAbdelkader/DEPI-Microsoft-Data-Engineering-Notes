from pathlib import Path
data = Path(__file__).resolve().parents[2] / 'data'
import csv
with (data / 'orders.csv').open(encoding='utf-8', newline='') as f:
    orders = list(csv.DictReader(f))
total = 0
for row in orders:
    if row['status'] != 'paid':
        continue
    total += int(row['amount'])
print(total)
assert total == 280
