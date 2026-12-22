# 18 · Grouping and Having

SQL and Database Management　/　[← 17](../../Lectures/17-nulls-and-aggregation/README.md) · [All sessions](../../README.md) · [19 →](../../Lectures/19-joins-and-fanout/README.md)

## عايز عملاء دفعوا مرتين على الأقل. أفلتر قبل الجمع ولا بعده؟

ترتيب التفكير المنطقي FROM ثم WHERE ثم GROUP BY ثم HAVING ثم SELECT ثم ORDER BY. المفتاح في GROUP BY بيحدد صف النتيجة بيمثل إيه. ده مختلف عن خطة التنفيذ الفعلية.

### مثال

استبعد غير المدفوع الأول، جمّع حسب العميل وبعدين طبّق HAVING COUNT(*) >= 2. عميل 1 دفع مرتين بإجمالي 200. لو جمعت كل الحالات هتجيب 240.

### ملفات التطبيق

[mysql8.sql](mysql8.sql) · [postgresql.sql](postgresql.sql) · [sql-server.sql](sql-server.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الجداول مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
SELECT customer_id, COUNT(*) AS n, SUM(amount) AS revenue
FROM orders WHERE status='paid'
GROUP BY customer_id HAVING COUNT(*) >= 2;
```

الناتج المتوقع بنفس ترتيب الأعمدة في نسخة PostgreSQL

```text
(1, 2, 200)
```

### جرّب بنفسك

اعرض الأيام اللي إيرادها المدفوع أكبر من 100 وعدّ عملاءها الفريدين.

[Quiz 18](../../Quizzes/18.md) · [Assignment 18](../../Assignments/18.md) · [Lab setup](../../START.md)

[← 17](../../Lectures/17-nulls-and-aggregation/README.md) · [All sessions](../../README.md) · [19 →](../../Lectures/19-joins-and-fanout/README.md)
