import sqlite3
db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE sales (id INTEGER PRIMARY KEY, version INTEGER, amount INTEGER)')
for event in [(1,1,120),(1,2,130),(1,1,120),(1,2,130)]:
    with db:
        db.execute('''INSERT INTO sales VALUES (?,?,?)
        ON CONFLICT(id) DO UPDATE SET version=excluded.version,
        amount=excluded.amount WHERE excluded.version > sales.version''',event)
    print(event,'->',db.execute('SELECT * FROM sales').fetchone())
db.close()
