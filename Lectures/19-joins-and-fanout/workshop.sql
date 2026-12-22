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

-- Inner join
SELECT c.id AS customer,o.id AS order_id FROM customers c
INNER JOIN orders o ON o.customer_id=c.id AND o.status='paid'
ORDER BY c.id,o.id;

-- Left join
SELECT c.id AS customer,o.id AS order_id FROM customers c
LEFT JOIN orders o ON o.customer_id=c.id AND o.status='paid'
ORDER BY c.id,o.id;

-- Right join
SELECT c.id AS customer,o.id AS order_id FROM orders o
RIGHT JOIN customers c ON o.customer_id=c.id AND o.status='paid'
ORDER BY c.id,o.id;

-- Full outer join
WITH source_a AS (SELECT id FROM orders WHERE id<=103),
source_b AS (SELECT id FROM orders WHERE id>=103)
SELECT a.id AS id_a,b.id AS id_b FROM source_a a
FULL OUTER JOIN source_b b ON a.id=b.id ORDER BY COALESCE(a.id,b.id);

-- Cross join
SELECT c.id, s.kind FROM customers c CROSS JOIN
(SELECT 'email' AS kind UNION ALL SELECT 'sms') s ORDER BY c.id,s.kind;

-- Self join
SELECT a.id AS first_id,b.id AS second_id FROM orders a
JOIN orders b ON a.customer_id=b.customer_id AND a.id<b.id
ORDER BY a.id,b.id;

-- Fanout
WITH items AS (SELECT 101 AS oid,50 AS price UNION ALL SELECT 101,50),
pays AS (SELECT 101 AS oid,70 AS paid UNION ALL SELECT 101,30)
SELECT COUNT(*) AS joined_rows,SUM(price) AS wrong_sales,
 SUM(DISTINCT price) AS also_wrong, SUM(paid) AS wrong_payments
FROM items JOIN pays USING(oid);

-- Aggregate first
WITH items AS (SELECT 101 AS oid,50 AS price UNION ALL SELECT 101,50),
pays AS (SELECT 101 AS oid,70 AS paid UNION ALL SELECT 101,30),
a AS (SELECT oid,SUM(price) AS sales FROM items GROUP BY oid),
b AS (SELECT oid,SUM(paid) AS payments FROM pays GROUP BY oid)
SELECT oid,sales,payments FROM a JOIN b USING(oid);
