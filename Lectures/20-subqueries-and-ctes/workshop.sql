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

-- Average order
SELECT id,amount FROM orders WHERE status='paid' AND amount>
(SELECT AVG(amount) FROM orders WHERE status='paid');

-- Customer average
SELECT a.id,a.amount FROM orders a WHERE a.status='paid' AND a.amount>
(SELECT AVG(b.amount) FROM orders b WHERE b.customer_id=a.customer_id AND b.status='paid');
