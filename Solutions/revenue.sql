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

-- Report
WITH paid AS (
 SELECT id, customer_id, amount,
        ROW_NUMBER() OVER(PARTITION BY customer_id ORDER BY day DESC,id DESC) AS rn
 FROM orders WHERE status='paid'
), totals AS (
 SELECT c.id, COUNT(p.id) AS n, COALESCE(SUM(p.amount),0) AS revenue,
        MAX(CASE WHEN p.rn=1 THEN p.id END) AS last_paid
 FROM customers c LEFT JOIN paid p ON p.customer_id=c.id
 GROUP BY c.id
)
SELECT id,n,revenue,last_paid,DENSE_RANK() OVER(ORDER BY revenue DESC) AS pos
FROM totals ORDER BY id;
