from pathlib import Path
data = Path(__file__).resolve().parents[2] / 'data'
import csv
with (data / 'orders.csv').open(encoding='utf-8', newline='') as f:
    orders = list(csv.DictReader(f))
# Local standard-library adapter to demonstrate an idempotent load.
import sqlite3
con = sqlite3.connect(':memory:')
con.execute('CREATE TABLE sales(id INTEGER PRIMARY KEY, amount INTEGER, status TEXT)')
for _ in range(2):
    with con:
        con.executemany('''INSERT INTO sales VALUES(?,?,?)
            ON CONFLICT(id) DO UPDATE SET amount=excluded.amount, status=excluded.status''',
            [(r['id'],r['amount'] or None,r['status']) for r in orders])
    result = con.execute("SELECT COUNT(*),SUM(CASE WHEN status='paid' THEN amount END) FROM sales").fetchone()
    print(result)
    assert result==(5,280)
con.close()
