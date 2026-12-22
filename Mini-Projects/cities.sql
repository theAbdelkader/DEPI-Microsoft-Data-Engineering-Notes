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
WITH payments AS (
    SELECT customer_id, SUM(amount) AS paid
    FROM orders WHERE status='paid'
    GROUP BY customer_id
)
SELECT c.city, COUNT(*) AS customers, COUNT(p.customer_id) AS payers,
       COALESCE(SUM(p.paid),0) AS revenue,
       100.0*COUNT(p.customer_id)/COUNT(*) AS conversion_pct
FROM customers c LEFT JOIN payments p ON c.id=p.customer_id
GROUP BY c.city ORDER BY c.city;
