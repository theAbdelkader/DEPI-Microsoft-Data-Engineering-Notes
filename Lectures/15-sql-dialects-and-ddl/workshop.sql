-- Run this whole file in a fresh practice connection.
CREATE TEMP TABLE customers (id INTEGER PRIMARY KEY, city TEXT);
CREATE TEMP TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(id),
    amount INTEGER CHECK (amount >= 0),
    status TEXT NOT NULL,
    day TEXT NOT NULL
);
INSERT INTO customers VALUES (1,'Cairo'),(2,'Giza'),(3,'Cairo'),(4,'Suez');
INSERT INTO orders VALUES
    (101,1,120,'paid','2026-01-01'),
    (102,2,80,'paid','2026-01-01'),
    (103,1,40,'cancelled','2026-01-02'),
    (104,3,NULL,'pending','2026-01-02'),
    (105,1,80,'paid','2026-01-03');

CREATE TEMP TABLE payments(payment_id INTEGER PRIMARY KEY,
order_id INTEGER NOT NULL REFERENCES orders(id), amount INTEGER NOT NULL CHECK(amount>0));
INSERT INTO payments VALUES(1,101,70),(2,101,50),(3,102,70);

-- Inspect inserted rows
SELECT * FROM payments ORDER BY payment_id;

-- Reconcile
SELECT o.id, o.amount, SUM(p.amount) AS received
FROM orders o JOIN payments p ON o.id=p.order_id
GROUP BY o.id,o.amount ORDER BY o.id;
