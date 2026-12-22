# 23 · Indexes and Query Plans

SQL and Database Management　/　[← 22](../../Lectures/22-transactions-and-isolation/README.md) · [All sessions](../../README.md) · [24 →](../../Lectures/24-views-and-database-logic/README.md)

## عملت Index والـOptimizer اختار Scan، كده في غلط؟

B-tree بيساعد في البحث المرتب والمدى. الـIndex ليه تكلفة تخزين وكتابة. المحرك بيختار خطة حسب الإحصاءات وعدد الـRows المتوقع. على Table صغير القراءة الكاملة ممكن تكون أرخص.

## Read a plan without memorizing it

افترض إنك فتحت EXPLAIN وشفت Seq Scan على orders مع إنك لسه عامل Index. قبل ما تكتب إن الـIndex مش شغال، بص على حجم الـTable. عندنا 5 Rows. المحرك ممكن يلاقيهم في مساحة صغيرة جدًا. إنه يقرأ الـIndex وبعدين يروح يجيب تفاصيل الطلبات ممكن يحتاج شغل أكتر من إنه يعدّي على الخمسة.

تعالى نكبر العينة جوه Session واحدة في PostgreSQL. المثال ده اختياري، بيستخدم TEMP Table باسم مختلف، وبيختفي لما تقفل الاتصال. جربه في بيئة تدريب.

```sql
CREATE TEMP TABLE plan_lab AS
SELECT i AS id,
       CASE WHEN i <= 99000 THEN 'paid' ELSE 'pending' END AS status,
       repeat('x', 120) AS payload
FROM generate_series(1,100000) AS g(i);

ANALYZE plan_lab;
EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM plan_lab WHERE status = 'pending';

CREATE INDEX plan_lab_status ON plan_lab(status);
ANALYZE plan_lab;
EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM plan_lab WHERE status = 'pending';
EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM plan_lab WHERE status = 'paid';
```

الرقم اللي نقدر نضمنه من الـData هو 1000 طلب pending و99000 paid. نوع الخطة وزمن التنفيذ بيعتمدوا على بيئة التشغيل. سجل Estimated Rows وActual Rows، وشوف الـFilter شال كام صف، وقارن الـBuffers اللي اتقرت. متقارنش أول تشغيل بارد بتشغيل لسه شايف البيانات في الـCache وتحسب الفرق كله لصالح الـIndex.

### Find the first bad estimate

لما تقرا خطة كبيرة، ابدأ من العمليات اللي بتجيب الـRows. لو أول Scan رجعت 1000 بدل ما الـEngine متوقع 10، النتيجة دي ممكن تدخل Join يتنفذ عدد مرات أكتر بكتير. بص على loops لأن الأرقام الفعلية في Nodes متكررة ممكن تتعرض كمتوسط لكل مرة. من الشائع تبص على عملية شكلها رخيص لكن اتعملت آلاف المرات.

آخر خطوة قبل الاحتفاظ بالـIndex إني أسأل مين هيدفع تكلفته. لو بحدّث status في كل خطوة من عمر الـOrder، كل انتقال ليه تكلفة صيانة. قيس الQuery اللي مهتم بيه ووقت إدخال Batch كاملة. التحسين الحقيقي يعتمد على شغل النظام كله.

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
