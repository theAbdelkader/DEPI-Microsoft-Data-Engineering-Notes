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

-- 01 Data types and defaults
SELECT id, CAST(amount AS DECIMAL(12,2)) AS base_amount,
       ROUND(CAST(amount AS DECIMAL(12,2))*0.14, 2) AS fee
FROM #orders WHERE status='paid' ORDER BY id;

-- 02 Top rows
SELECT id, amount FROM #orders
WHERE status='paid'
ORDER BY amount DESC, id
OFFSET 1 ROWS FETCH NEXT 2 ROWS ONLY;

-- 03 Clean a label
SELECT id, UPPER(TRIM(city)) AS city_label,
       SUBSTRING(city,1,2) AS prefix, LEN(city) AS n_chars,
       CONCAT(id, '-', city) AS display_name
FROM #customers ORDER BY id;

-- 04 Five days later
SELECT id, CAST(day AS DATE) AS created_on,
       DATEADD(day,5,CAST(day AS DATE)) AS follow_up,
       YEAR(CAST(day AS DATE)) AS year_number, MONTH(CAST(day AS DATE)) AS month_number
FROM #orders ORDER BY id;

-- 05 Safe rate
SELECT ROUND(100.0 * COUNT(CASE WHEN status='paid' THEN 1 END)
             / NULLIF(COUNT(*),0), 2) AS paid_pct
FROM #orders;

-- 06 First non-null value
SELECT id, amount,
       COALESCE(CAST(amount AS VARCHAR(32)), 'missing') AS amount_display
FROM #orders ORDER BY id;

-- 07 Grouped conditions
SELECT customer_id, COUNT(*) AS all_orders,
       COUNT(CASE WHEN status='paid' THEN 1 END) AS paid_orders,
       SUM(CASE WHEN status='paid' THEN amount ELSE 0 END) AS spent
FROM #orders
GROUP BY customer_id
HAVING COUNT(*) >= 2
ORDER BY customer_id;

-- 08 Keep every customer
SELECT c.id, c.city, MAX(o.day) AS last_paid_order_day,
       COUNT(o.id) AS n
FROM #customers c LEFT JOIN #orders o
  ON c.id=o.customer_id AND o.status='paid'
GROUP BY c.id,c.city ORDER BY c.id;

-- 09 Full comparison
WITH left_list AS (SELECT id FROM #orders WHERE id<=103),
     right_list AS (SELECT id FROM #orders WHERE id>=103)
SELECT a.id AS id_left,b.id AS id_right FROM left_list a FULL OUTER JOIN right_list b ON a.id=b.id ORDER BY COALESCE(a.id,b.id);

-- 10 Above the city mean
WITH paid AS (
 SELECT o.id,c.city,CAST(o.amount AS DECIMAL(12,2)) AS amount
 FROM #orders o JOIN #customers c ON o.customer_id=c.id
 WHERE o.status='paid'
), per_city AS (
 SELECT city, AVG(amount) AS avg_amount FROM paid GROUP BY city
)
SELECT p.id,p.city,p.amount,a.avg_amount FROM paid p
JOIN per_city a ON p.city=a.city
WHERE p.amount>a.avg_amount ORDER BY p.id;

-- 11 Running balance
SELECT id, amount,
       LAG(amount) OVER (ORDER BY day,id) AS prior_amount,
       SUM(amount) OVER (ORDER BY day,id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS balance,
       DENSE_RANK() OVER (ORDER BY amount DESC) AS tier
FROM #orders WHERE status='paid' ORDER BY day,id;

