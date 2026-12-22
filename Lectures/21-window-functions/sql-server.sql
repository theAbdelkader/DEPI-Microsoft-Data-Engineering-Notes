-- SQL Server temporary tables. FK omitted on temporary tables.
-- Run this whole file in a fresh practice connection.
CREATE TABLE #customers (id INTEGER PRIMARY KEY, city VARCHAR(32));
CREATE TABLE #orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    amount INTEGER CHECK (amount >= 0),
    status VARCHAR(32) NOT NULL,
    day VARCHAR(32) NOT NULL
);
INSERT INTO #customers VALUES (1,'Cairo'),(2,'Giza'),(3,'Cairo'),(4,'Suez');
INSERT INTO #orders VALUES
    (101,1,120,'paid','2026-01-01'),
    (102,2,80,'paid','2026-01-01'),
    (103,1,40,'cancelled','2026-01-02'),
    (104,3,NULL,'pending','2026-01-02'),
    (105,1,80,'paid','2026-01-03');

SELECT id, amount,
       RANK() OVER(ORDER BY amount DESC) AS price_rank,
       LAG(amount) OVER(ORDER BY day,id) AS previous_amount,
       SUM(amount) OVER(ORDER BY day,id ROWS UNBOUNDED PRECEDING) AS running
FROM #orders WHERE status='paid' ORDER BY day,id;
