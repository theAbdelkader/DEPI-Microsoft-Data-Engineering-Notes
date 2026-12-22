# 19 · Joins and Fanout

SQL and Database Management　/　[← 18](../../Lectures/18-grouping-and-having/README.md) · [All sessions](../../README.md) · [20 →](../../Lectures/20-subqueries-and-ctes/README.md)

## إزاي LEFT JOIN يخفي عميل مع إنه المفروض يحافظ عليه؟

INNER بياخد المتطابق، LEFT بيحافظ على اليسار، RIGHT العكس وFULL بيحافظ على الناحيتين لو المحرك بيدعمه. شرط على اليمين في WHERE ممكن يستبعد الصفوف اللي قيمتها NULL بعد الربط.

### مثال

اربط العملاء بالطلبات وخلي status='paid' جوه ON. عميل 4 من السويس معندوش طلبات، وعميل 3 طلبه معلّق. الاتنين لازم يظهروا بصفر. عدّ o.id عشان الصف اللي من غير طلب مايتحسبش.

```mermaid
flowchart TD
    A[Order 101] --> B[3 lines]
    A --> C[2 payments]
    B --> D[Sum by order]
    C --> E[Sum by order]
    D --> F[Join at order grain]
    E --> F
```

### ملفات التطبيق

[mysql8.sql](mysql8.sql) · [postgresql.sql](postgresql.sql) · [sql-server.sql](sql-server.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الجداول مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
SELECT c.id, COUNT(o.id) AS n, COALESCE(SUM(o.amount),0) AS revenue
FROM customers c
LEFT JOIN orders o ON c.id=o.customer_id AND o.status='paid'
GROUP BY c.id ORDER BY c.id;
```

الناتج المتوقع بنفس ترتيب الأعمدة في نسخة PostgreSQL

```text
(1, 2, 200)
(2, 1, 80)
(3, 0, 0)
(4, 0, 0)
```

### جرّب بنفسك

اعرض عدد المدفوع وإجماليه لكل عميل حتى لو صفر.

[Quiz 19](../../Quizzes/19.md) · [Assignment 19](../../Assignments/19.md) · [Lab setup](../../START.md)

[← 18](../../Lectures/18-grouping-and-having/README.md) · [All sessions](../../README.md) · [20 →](../../Lectures/20-subqueries-and-ctes/README.md)
