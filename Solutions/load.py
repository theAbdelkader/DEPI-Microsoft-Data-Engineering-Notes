import sqlite3
from pathlib import Path
import pandas as pd
folder = Path(__file__).resolve().parents[1]/'data'
orders = pd.read_csv(folder/'orders.csv',dtype={'amount':'Int64'})
customers = pd.read_csv(folder/'customers.csv')

def verify(frame):
    if not frame.id.is_unique or frame.id.isna().any():
        raise ValueError('invalid key')

verify(orders)
verify(customers)
try:
    verify(pd.concat([customers,customers.iloc[[0]]]))
except ValueError:
    print('duplicate customer rejected')
else:
    raise AssertionError('expected duplicate key')
joined = orders.merge(customers,left_on='customer_id',right_on='id',
                      how='left',validate='many_to_one',indicator=True)
assert joined['_merge'].eq('both').all()
db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE orders(id INTEGER PRIMARY KEY, amount INTEGER, status TEXT, rev INTEGER)')
def load(rows):
    with db:
        for row in rows:
            change = db.execute('''INSERT INTO orders VALUES(?,?,?,?)
                ON CONFLICT(id) DO UPDATE SET amount=excluded.amount,
                status=excluded.status,rev=excluded.rev WHERE excluded.rev>orders.rev''',row)
            if not change.rowcount:
                print('ignored',row[0],row[3])
first = [(int(row.id),None if pd.isna(row.amount) else int(row.amount),row.status,1)
         for row in orders.itertuples()]
load(first)
for batch in [[(101,130,'paid',2)],first,[(101,130,'paid',2)]]:
    load(batch)
    result=db.execute("SELECT COUNT(*), SUM(CASE WHEN status='paid' THEN amount END) FROM orders").fetchone()
    assert result==(5,290)
    assert db.execute("SELECT amount FROM orders WHERE id=104").fetchone()==(None,)
    print(result)
db.close()
