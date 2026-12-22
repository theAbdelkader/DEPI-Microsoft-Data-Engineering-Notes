# 14 · Relational Design

SQL and Database Management　/　[← 13](../../Lectures/13-rest-apis-and-json/README.md) · [All sessions](../../README.md) · [15 →](../../Lectures/15-sql-dialects-and-ddl/README.md)

## ينفع أحط اسم العميل في كل طلب وخلاص؟

الـTable بيمثل كيان أو علاقة. Primary Key بيميز الصف وForeign Key بيربطه بمفتاح موجود. في علاقة 1:N عميل واحد يقدر يعمل طلبات كتير فبنحط customer_id ناحية الطلبات. ERD رسم للكيانات والعلاقات.

### مثال

عميل 1 ظهر في 3 طلبات. لو كررت المدينة وغيرتها في صف واحد هتعمل Update Anomaly. في 1NF بنحفظ قيم ذرية، 2NF بنمنع اعتماد صفة على جزء من مفتاح مركب، و3NF بنعالج التبعيات الانتقالية غير المناسبة.

```mermaid
flowchart TD
    A[Customers] -->|1 to many| B[Orders]
    B -->|1 to many| C[Order lines]
    D[Products] -->|1 to many| C
```

### ملفات التطبيق

[postgresql.sql](postgresql.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الجداول مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
SELECT c.id, c.city, o.id AS order_id
FROM customers c LEFT JOIN orders o ON o.customer_id=c.id
ORDER BY c.id, o.id;
```

الناتج المتوقع بنفس ترتيب الأعمدة في نسخة PostgreSQL

```text
(1, 'Cairo', 101)
(1, 'Cairo', 103)
(1, 'Cairo', 105)
(2, 'Giza', 102)
(3, 'Cairo', 104)
(4, 'Suez', NULL)
```

### جرّب بنفسك

افصل جدول order_id وcustomer_id وcity وline_no وproduct_id وqty لعلاقات سليمة.

[Quiz 14](../../Quizzes/14.md) · [Assignment 14](../../Assignments/14.md) · [Lab setup](../../START.md)

[← 13](../../Lectures/13-rest-apis-and-json/README.md) · [All sessions](../../README.md) · [15 →](../../Lectures/15-sql-dialects-and-ddl/README.md)
