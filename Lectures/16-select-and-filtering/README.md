# 16 · Select and Filtering

SQL and Database Management　/　[← 15](../../Lectures/15-sql-dialects-and-ddl/README.md) · [All sessions](../../README.md) · [17 →](../../Lectures/17-nulls-and-aggregation/README.md)

## إزاي أرجّع أغلى طلبين مدفوعين من غير نتيجة تتغير كل مرة؟

SELECT بيحدد الأعمدة، FROM المصدر، WHERE بتفلتر الصفوف وORDER BY بترتب. DESC تنازلي. عند تعادل المبلغ ضيف id لكسر التعادل. SQL Server بيستخدم TOP، والاتنين التانيين بيدعموا LIMIT.

### مثال

المبلغ 80 متكرر للطلبين 102 و105. ترتيب amount DESC ثم id ASC بيختار 101 و102. BETWEEN شامل الحدين وIN للاختيار من مجموعة وLIKE للبحث بنمط.

### من أول SELECT

```sql
SELECT id, amount FROM orders;
SELECT DISTINCT status FROM orders;
SELECT id, amount FROM orders WHERE status = 'paid';
SELECT id FROM orders WHERE status IN ('paid','pending') AND amount >= 100;
```

الأولى بتعرض عمودين لخمس طلبات. التانية بتشيل تكرار الحالة من العرض. التالتة هترجع 3 طلبات. الأخيرة هترجع 101 بس. في LIKE علامة % لأي عدد حروف و_ لحرف واحد. نفّذ السطور في نفس التبويب بعد إنشاء جداول التدريب.

### ملفات التطبيق

[mysql8.sql](mysql8.sql) · [postgresql.sql](postgresql.sql) · [sql-server.sql](sql-server.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الجداول مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
SELECT id, amount
FROM orders
WHERE status='paid'
ORDER BY amount DESC, id ASC
LIMIT 2;
```

الناتج المتوقع بنفس ترتيب الأعمدة في نسخة PostgreSQL

```text
(101, 120)
(102, 80)
```

### جرّب بنفسك

هات المدفوع من 80 إلى 120 بالترتيب العكسي للـid عند التعادل.

[Quiz 16](../../Quizzes/16.md) · [Assignment 16](../../Assignments/16.md) · [Lab setup](../../START.md)

[← 15](../../Lectures/15-sql-dialects-and-ddl/README.md) · [All sessions](../../README.md) · [17 →](../../Lectures/17-nulls-and-aggregation/README.md)
