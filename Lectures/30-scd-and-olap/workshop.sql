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

CREATE TEMP TABLE history(sk INTEGER PRIMARY KEY, customer_id INTEGER,
 city TEXT,valid_from TEXT,valid_to TEXT);
INSERT INTO history VALUES (81,7,'Cairo','2026-01-01','2026-03-01'),
(92,7,'Giza','2026-03-01',NULL);

-- As of join
WITH events AS (
 SELECT 7 AS customer_id,'2026-02-28' AS event_day
 UNION ALL SELECT 7,'2026-03-01')
SELECT e.event_day,d.sk,d.city FROM events e LEFT JOIN history d
 ON e.customer_id=d.customer_id AND e.event_day>=d.valid_from
 AND (e.event_day<d.valid_to OR d.valid_to IS NULL)
ORDER BY e.event_day;
