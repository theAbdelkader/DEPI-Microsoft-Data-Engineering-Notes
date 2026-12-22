# 21 · Window Functions

SQL and Database Management　/　[← 20](../../Lectures/20-subqueries-and-ctes/README.md) · [All sessions](../../README.md) · [22 →](../../Lectures/22-transactions-and-isolation/README.md)

## أجيب ترتيب كل طلب وأفضل شايف تفاصيله إزاي؟

الـWindow بتحسب على مجموعة من غير اختصار الصفوف. PARTITION BY بيبدأ مجموعة مستقلة وORDER BY بيحدد الترتيب داخلها. ROW_NUMBER رقم فريد، RANK بيسيب فجوة بعد التعادل وDENSE_RANK لأ.

### مثال

للقيم 120 و80 و80 و40، الرتب 1 و2 و2 و4، والـDense آخرها 3. LAG يرجع السابق وLEAD التالي. للتراكم صف بصف حدد ROWS وترتيب فريد.

### ملفات التطبيق

[mysql8.sql](mysql8.sql) · [postgresql.sql](postgresql.sql) · [sql-server.sql](sql-server.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الجداول مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
SELECT id, amount,
       RANK() OVER(ORDER BY amount DESC) AS price_rank,
       LAG(amount) OVER(ORDER BY day,id) AS previous_amount,
       SUM(amount) OVER(ORDER BY day,id ROWS UNBOUNDED PRECEDING) AS running
FROM orders WHERE status='paid' ORDER BY day,id;
```

الناتج المتوقع بنفس ترتيب الأعمدة في نسخة PostgreSQL

```text
(101, 120, 1, NULL, 120)
(102, 80, 2, 120, 200)
(105, 80, 2, 80, 280)
```

### جرّب بنفسك

احسب إجمالي المدفوع التراكمي بترتيب اليوم ثم الطلب وفرق كل مبلغ عن السابق.

[Quiz 21](../../Quizzes/21.md) · [Assignment 21](../../Assignments/21.md) · [Lab setup](../../START.md)

[← 20](../../Lectures/20-subqueries-and-ctes/README.md) · [All sessions](../../README.md) · [22 →](../../Lectures/22-transactions-and-isolation/README.md)
