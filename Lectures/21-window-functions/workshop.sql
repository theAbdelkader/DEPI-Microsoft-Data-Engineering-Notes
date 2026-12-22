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

-- Ties
SELECT id,amount,ROW_NUMBER() OVER(ORDER BY amount DESC,id) AS rn,
 RANK() OVER(ORDER BY amount DESC) AS rnk,
 DENSE_RANK() OVER(ORDER BY amount DESC) AS dense
FROM orders WHERE amount IS NOT NULL ORDER BY amount DESC,id;

-- Frame
SELECT id,day,SUM(amount) OVER(ORDER BY day RANGE UNBOUNDED PRECEDING) AS by_day,
 SUM(amount) OVER(ORDER BY day,id ROWS UNBOUNDED PRECEDING) AS by_row
FROM orders WHERE status='paid' ORDER BY day,id;

-- Latest per customer
WITH numbered AS (
 SELECT id,customer_id,ROW_NUMBER() OVER(
 PARTITION BY customer_id ORDER BY day DESC,id DESC) AS rn
 FROM orders WHERE status='paid')
SELECT id,customer_id FROM numbered WHERE rn=1 ORDER BY customer_id;
