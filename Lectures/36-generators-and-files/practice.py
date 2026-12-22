from pathlib import Path
data = Path(__file__).resolve().parents[2] / 'data'
import csv

def paid():
    with (data/'orders.csv').open(encoding='utf-8',newline='') as source:
        for row in csv.DictReader(source):
            if row['status']=='paid':
                yield int(row['amount'])

stream = paid()
first, second = sum(stream), sum(stream)
print(first,second)
assert (first,second)==(280,0)
