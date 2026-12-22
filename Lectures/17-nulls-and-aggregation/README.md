# 17 · Nulls and Aggregation

SQL and Database Management　/　[← 16](../../Lectures/16-select-and-filtering/README.md) · [All sessions](../../README.md) · [18 →](../../Lectures/18-grouping-and-having/README.md)

## ليه متوسط نفس العمود بيطلع 80 مرة و64 مرة؟

NULL معناها غير معلوم. استخدم IS NULL. COUNT(*) بيعد كل الصفوف وCOUNT(amount) القيم المعروفة. AVG بيتجاهل الناقص، وCOALESCE بيختار أول قيمة معروفة. CASE بيسمح تربط الحساب بشرط.

### مثال

كل الحالات مجموعها المعروف 320. القسمة على 4 تدي 80، واستبدال الناقص بصفر يقسم على 5 ويدي 64. الاتنين مختلفين عن متوسط المدفوع. عشرّي البسط قبل القسمة الصحيحة.

### ملفات التطبيق

[mysql8.sql](mysql8.sql) · [postgresql.sql](postgresql.sql) · [sql-server.sql](sql-server.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الجداول مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
SELECT COUNT(*) AS n, COUNT(amount) AS known,
       AVG(1.0*amount) AS mean_known, AVG(1.0*COALESCE(amount,0)) AS mean_zero
FROM orders;
```

الناتج المتوقع بنفس ترتيب الأعمدة في نسخة PostgreSQL

```text
(5, 4, 80.0, 64.0)
```

### جرّب بنفسك

احسب عدد الناقص ونسبة اكتمال المبلغ من غير قسمة على صفر.

[Quiz 17](../../Quizzes/17.md) · [Assignment 17](../../Assignments/17.md) · [Lab setup](../../START.md)

[← 16](../../Lectures/16-select-and-filtering/README.md) · [All sessions](../../README.md) · [18 →](../../Lectures/18-grouping-and-having/README.md)
