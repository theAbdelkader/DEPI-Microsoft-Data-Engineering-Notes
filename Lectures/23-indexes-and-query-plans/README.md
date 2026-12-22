# 23 · Indexes and Query Plans

SQL and Database Management　/　[← 22](../../Lectures/22-transactions-and-isolation/README.md) · [All sessions](../../README.md) · [24 →](../../Lectures/24-views-and-database-logic/README.md)

## عملت Index والـOptimizer اختار Scan، كده في غلط؟

B-tree بيساعد في البحث المرتب والمدى. الـIndex ليه تكلفة تخزين وكتابة. المحرك بيختار خطة حسب الإحصاءات وعدد الصفوف المتوقع. على جدول صغير القراءة الكاملة ممكن تكون أرخص.

### مثال

فهرس (customer_id,day) مناسب لعميل محدد وفترة. البحث باليوم وحده ممكن يستفيد أقل بسبب ترتيب المفاتيح. قارن الخطة قبل وبعد على بيانات ممثلة للحجم الحقيقي.

### ملفات التطبيق

[postgresql.sql](postgresql.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الجداول مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
CREATE INDEX ix_orders ON orders(customer_id,day DESC,id DESC);
EXPLAIN SELECT id FROM orders WHERE customer_id=1 ORDER BY day DESC,id DESC LIMIT 1;
```

دور على Scan أو Index في الخطة. التكلفة ونوع الخطة بيعتمدوا على الإحصاءات.

### جرّب بنفسك

اختار فهرس لاستعلام بيجيب آخر طلب لعميل وافسر كسر التعادل.

[Quiz 23](../../Quizzes/23.md) · [Assignment 23](../../Assignments/23.md) · [Lab setup](../../START.md)

[← 22](../../Lectures/22-transactions-and-isolation/README.md) · [All sessions](../../README.md) · [24 →](../../Lectures/24-views-and-database-logic/README.md)
