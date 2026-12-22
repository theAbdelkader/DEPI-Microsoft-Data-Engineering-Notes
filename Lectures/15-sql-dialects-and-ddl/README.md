# 15 · SQL Dialects and DDL

SQL and Database Management　/　[← 14](../../Lectures/14-relational-design/README.md) · [All sessions](../../README.md) · [16 →](../../Lectures/16-select-and-filtering/README.md)

## لو اتعلمت SQL Server هبدأ من الصفر في MySQL؟

DDL بتحدد شكل الجدول زي CREATE وALTER. DML بتغيّر صفوفه وDCL بتدير الصلاحيات وTCL بتتحكم في المعاملات. SSMS واجهة لإدارة SQL Server والـEngine هو اللي بينفذ.

### مثال

في SQL Server المفتاح التلقائي غالبًا IDENTITY، في MySQL اسمه AUTO_INCREMENT وفي PostgreSQL ينفع GENERATED AS IDENTITY. استخدمنا IDs صريحة لنفس البيانات عشان المقارنة تبقى عادلة.

### أقرأ تعريف الجدول إزاي؟

```sql
CREATE TABLE payments (
    payment_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    amount DECIMAL(12,2) NOT NULL CHECK (amount > 0),
    FOREIGN KEY (order_id) REFERENCES orders(id)
);
```

ده مقطع شرح لجدول دائم في قاعدة تدريب فيها orders دائم. كل سطر دفع له مفتاحه، وطلب واحد ينفع يتقسم على دفعتين. في DECIMAL(12,2) الرقم 12 هو إجمالي الخانات ومنهم خانتين بعد العلامة. ALTER لتعديل البنية. DELETE بيحذف صفوف حسب شرط وDROP بيشيل الكيان نفسه. صلاحيات GRANT وREVOKE محتاجة حساب إدارة مناسب.

### ملفات التطبيق

[mysql8.sql](mysql8.sql) · [postgresql.sql](postgresql.sql) · [sql-server.sql](sql-server.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الجداول مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
SELECT id, amount FROM orders WHERE amount IS NULL;
```

الناتج المتوقع بنفس ترتيب الأعمدة في نسخة PostgreSQL

```text
(104, NULL)
```

### جرّب بنفسك

صمّم جدول دفعات بمفتاح فريد ومبلغ موجب وإشارة لطلب موجود.

[Quiz 15](../../Quizzes/15.md) · [Assignment 15](../../Assignments/15.md) · [Lab setup](../../START.md)

[← 14](../../Lectures/14-relational-design/README.md) · [All sessions](../../README.md) · [16 →](../../Lectures/16-select-and-filtering/README.md)
