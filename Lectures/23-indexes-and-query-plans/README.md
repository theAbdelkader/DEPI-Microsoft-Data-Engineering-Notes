# 23 · Indexes and Query Plans

SQL and Database Management　/　[← 22](../../Lectures/22-transactions-and-isolation/README.md) · [All sessions](../../README.md) · [24 →](../../Lectures/24-views-and-database-logic/README.md)

## عملت Index والـOptimizer اختار Scan، كده في غلط؟

B-tree بيساعد في البحث المرتب والمدى. الـIndex ليه تكلفة تخزين وكتابة. المحرك بيختار خطة حسب الإحصاءات وعدد الـRows المتوقع. على Table صغير القراءة الكاملة ممكن تكون أرخص.

## What the optimizer sees

الـIndex المركب على (customer_id,day) شبه دليل مترتب بالعميل وجوّه كل عميل بالتاريخ. لما أقول العميل 1 من يوم كذا ليوم كذا بدور على منطقة متجاورة. لما أقول كل العملاء في يوم معين، اليوم متوزع جوه مجموعات كتير.

في الـExecution Plan ابص على عدد الـRows المتوقع مقابل الفعلي، ومين اتقرأ الأول، وهل فيه Sort كبير. Nested Loop ممكن يبقى مناسب لو عندي Rows قليلة ومعاها Lookup سريع. Hash Join بيجهز Hash Table لناحية ويجرب التانية عليها. Merge Join بيستفيد من ترتيب مناسب للناحيتين.

قبل ما أقرر Index بعينه، شغّل نفس الـQuery على عميل عنده طلبين وعميل عنده نص المبيعات. لو الـOptimizer توقّع 10 ورجع مليون، راجع Statistics وتوزيع القيم. EXPLAIN ANALYZE في PostgreSQL بينفّذ الـStatement فعلًا، خليك في SELECT للتجربة.

### Worked example

Index (customer_id,day) مناسب لعميل محدد وفترة. البحث باليوم وحده ممكن يستفيد أقل بسبب ترتيب المفاتيح. قارن الخطة قبل وبعد على Data ممثلة للحجم الحقيقي.

### Lab files

[postgresql.sql](postgresql.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الـTables مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
CREATE INDEX ix_orders ON orders(customer_id,day DESC,id DESC);
EXPLAIN SELECT id FROM orders WHERE customer_id=1 ORDER BY day DESC,id DESC LIMIT 1;
```

دور على Scan أو Index في الخطة. التكلفة ونوع الخطة بيعتمدوا على الإحصاءات.

### Try it yourself

اختار Index لQuery بيجيب آخر طلب لعميل وافسر كسر التعادل.

<details>
<summary>Show walkthrough</summary>

ابدأ بـ(customer_id,day DESC,id DESC). المساواة الأول والترتيب بعدها. قارن estimated وactual rows في بيئة اختبار قبل الاعتماد.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 06](../../Quizzes/06.md) · [Module assignment · 04](../../Assignments/04.md)

[← 22](../../Lectures/22-transactions-and-isolation/README.md) · [All sessions](../../README.md) · [24 →](../../Lectures/24-views-and-database-logic/README.md)
