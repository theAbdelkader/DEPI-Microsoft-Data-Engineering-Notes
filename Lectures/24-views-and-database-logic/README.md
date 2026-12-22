# 24 · Views and Database Logic

SQL and Database Management　/　[← 23](../../Lectures/23-indexes-and-query-plans/README.md) · [All sessions](../../README.md) · [25 →](../../Lectures/25-mongodb-documents-and-aggregation/README.md)

## أكتب تعريف المدفوع في كل تقرير ولا أوحّده؟

View استعلام مسمى. Materialized View بتخزن ناتج محتاج Refresh حسب المحرك. Function بترجع قيمة أو جدول وProcedure مناسبة لتنفيذ خطوات. Trigger بيتنفذ عند حدث زي INSERT فممكن يخفي شغل عن القارئ.

### مثال

اعمل View للمدفوع فقط. لو اتغيرت حالة 104 هتتغير نتيجة الاستعلام العادي مع رؤية التعديل. نسخة متخزنة محتاجة سياسة تحديث واضحة. UNION بيشيل الصفوف المتطابقة وUNION ALL بيحتفظ بيها.

### ملفات التطبيق

[postgresql.sql](postgresql.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الجداول مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
CREATE TEMP VIEW sales_daily AS
SELECT day, SUM(amount) AS revenue FROM orders WHERE status='paid' GROUP BY day;
SELECT * FROM sales_daily ORDER BY day;
```

الناتج المتوقع بنفس ترتيب الأعمدة في نسخة PostgreSQL

```text
('2026-01-01', 200)
('2026-01-03', 80)
```

### جرّب بنفسك

صمّم واجهة قراءة تعرض اليوم والإيراد فقط لفريق المتابعة.

[Quiz 24](../../Quizzes/24.md) · [Assignment 24](../../Assignments/24.md) · [Lab setup](../../START.md)

[← 23](../../Lectures/23-indexes-and-query-plans/README.md) · [All sessions](../../README.md) · [25 →](../../Lectures/25-mongodb-documents-and-aggregation/README.md)
