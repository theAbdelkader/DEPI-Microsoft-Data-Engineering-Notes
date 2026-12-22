# 22 · Transactions and Isolation

SQL and Database Management　/　[← 21](../../Lectures/21-window-functions/README.md) · [All sessions](../../README.md) · [23 →](../../Lectures/23-indexes-and-query-plans/README.md)

## لو اتخصم رصيد ومفيش تسجيل للدفع، إيه اللي ناقص؟

Transaction بتجمع خطوات في وحدة. Atomicity كلها أو ولا خطوة، Consistency الحفاظ على القيود، Isolation تنظيم التداخل، Durability بقاء ما تم اعتماده. COMMIT يثبت وROLLBACK يلغي التعديلات غير المعتمدة.

### مثال

لو اتنين قرأوا مخزون 1 قبل الخصم، ممكن الاتنين يحجزوا. نفّذ UPDATE مشروط بـstock>0 وافحص عدد الصفوف المتأثرة جوه نفس المعاملة. مستويات العزل بتحدد إيه اللي المعاملات تشوفه.

### مثال DML داخل تجربة PostgreSQL

بعد إعداد بيانات الملف، شغّل الكتلة كلها في نفس الاتصال.

```sql
BEGIN;
INSERT INTO orders VALUES (106,2,50,'pending','2026-01-04');
UPDATE orders SET status='paid' WHERE id=106;
DELETE FROM orders WHERE id=106 AND status='pending';
SELECT status FROM orders WHERE id=106;
ROLLBACK;
```

الحذف هيأثر على صفر صف لأن الحالة اتغيرت. الاستعلام جوه المعاملة هيشوف paid. بعد التراجع مش هتلاقي 106. جرّب دايمًا SELECT بنفس شرط التعديل الأول.

### ملفات التطبيق

[postgresql.sql](postgresql.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الجداول مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
BEGIN;
UPDATE orders SET amount=130 WHERE id=101;
SELECT SUM(amount) FROM orders WHERE status='paid';
ROLLBACK;
SELECT SUM(amount) FROM orders WHERE status='paid';
```

الناتج المتوقع بنفس ترتيب الأعمدة في نسخة PostgreSQL

```text
(290,)
(280,)
```

### جرّب بنفسك

اكتب خطوات تحويل 30 من حساب رصيده 20 لآخر من غير خلق فلوس.

[Quiz 22](../../Quizzes/22.md) · [Assignment 22](../../Assignments/22.md) · [Lab setup](../../START.md)

[← 21](../../Lectures/21-window-functions/README.md) · [All sessions](../../README.md) · [23 →](../../Lectures/23-indexes-and-query-plans/README.md)
