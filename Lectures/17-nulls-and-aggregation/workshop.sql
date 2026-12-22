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

-- Three cases
SELECT id, CASE WHEN amount=80 THEN 'equal'
    WHEN amount<>80 THEN 'different' ELSE 'unknown' END AS result
FROM orders ORDER BY id;

-- Different denominators
SELECT AVG(amount) AS known, AVG(COALESCE(amount,0)) AS zero_filled,
COUNT(DISTINCT amount) AS unique_values FROM orders;
