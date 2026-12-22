-- Run this whole file in a fresh practice connection.
CREATE TEMPORARY TABLE customers (id INTEGER PRIMARY KEY, city TEXT);
CREATE TEMPORARY TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(id),
    amount INTEGER CHECK (amount >= 0),
    status VARCHAR(16) NOT NULL,
    day VARCHAR(10) NOT NULL
);
INSERT INTO customers VALUES (1,'Cairo'),(2,'Giza'),(3,'Cairo'),(4,'Suez');
INSERT INTO orders VALUES
    (101,1,120,'paid','2026-01-01'),
    (102,2,80,'paid','2026-01-01'),
    (103,1,40,'cancelled','2026-01-02'),
    (104,3,NULL,'pending','2026-01-02'),
    (105,1,80,'paid','2026-01-03');

WITH totals AS (
    SELECT customer_id, SUM(amount) AS revenue
    FROM orders WHERE status='paid' GROUP BY customer_id
)
SELECT * FROM totals WHERE revenue > (SELECT AVG(1.0*revenue) FROM totals);
