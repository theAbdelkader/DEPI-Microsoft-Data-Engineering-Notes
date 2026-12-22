# 20 · Subqueries and CTEs

SQL and Database Management　/　[← 19](../../Lectures/19-joins-and-fanout/README.md) · [All sessions](../../README.md) · [21 →](../../Lectures/21-window-functions/README.md)

## إزاي أقارن كل عميل بمتوسط إجماليات العملاء؟

Subquery استعلام جوه استعلام. CTE نتيجة مسماة بتعيش لمدة statement واحدة وبتسهل فصل مراحل الحساب. Correlated Subquery بتشير لصف خارجي. كتابة WITH مش ضمان لتخزين النتيجة أو تسريعها.

### مثال

الأول اجمع المدفوع لكل عميل دافع. عندي 200 و80. المتوسط 140. أقارن بالمستوى ده، لو استخدمت AVG على الطلبات مباشرة هيبقى 93.33.

### ملفات التطبيق

[mysql8.sql](mysql8.sql) · [postgresql.sql](postgresql.sql) · [sql-server.sql](sql-server.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الجداول مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
WITH totals AS (
    SELECT customer_id, SUM(amount) AS revenue
    FROM orders WHERE status='paid' GROUP BY customer_id
)
SELECT * FROM totals WHERE revenue > (SELECT AVG(1.0*revenue) FROM totals);
```

الناتج المتوقع بنفس ترتيب الأعمدة في نسخة PostgreSQL

```text
(1, 200)
```

### جرّب بنفسك

هات العملاء اللي معندهمش أي طلب مدفوع باستخدام NOT EXISTS.

[Quiz 20](../../Quizzes/20.md) · [Assignment 20](../../Assignments/20.md) · [Lab setup](../../START.md)

[← 19](../../Lectures/19-joins-and-fanout/README.md) · [All sessions](../../README.md) · [21 →](../../Lectures/21-window-functions/README.md)
