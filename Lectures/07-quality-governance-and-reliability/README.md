# 07 · Quality Governance and Reliability

Data Engineering Fundamentals　/　[← 06](../../Lectures/06-batch-and-streaming/README.md) · [All sessions](../../README.md) · [08 →](../../Lectures/08-python-types-and-operators/README.md)

## الـPipeline أخضر بس الإيراد صفر، أثق فيه؟

Data Profiling يعني أستكشف القيم وتوزيعها قبل فرض قواعد. بفحص Completeness وUniqueness وValidity وFreshness. الـLineage بيربط الناتج بالمصدر، والـCatalog مكان للبحث عن وصف الـData ومالكها وصلاحياتها.

## Quality gates

بفصل أي Check لقرارين. إيه اللي بقيسه؟ ولو القياس فشل هعمل إيه؟ فشل نوع مبلغ في صف واحد مش زي اختفاء عمود المبلغ بالكامل. الأول ممكن أعزله، التاني غالبًا كسر في الـContract.

عندي 1000 Row، منهم 20 ناقصين Customer ID و15 ناقصين Amount وفيه 5 في المشكلتين. عدد الـRows اللي فيها مشكلة 20 + 15 − 5 = 30. لو كتبت Reject لكل سبب هتلاقي 35 سجل أخطاء. ينفع، بس متحسبهمش 35 Order مرفوض.

اعمل Error Log فيه batch_id وrow_id وrule_id مع سبب مفهوم. احسب عدد الـRows المرفوضة بالـDistinct على معرّف الصف الأصلي داخل الـBatch، خصوصًا لو الـBusiness Key نفسه ناقص. بعد التصليح أعد نفس القواعد واحفظ نتيجة الفحصين.

### Worked example

لو هدفنا SLO إن 99% من الدفعات تتنشر في ميعادها، الـSLI هو النسبة الفعلية. من 200 دفعة اتأخر 3 يبقى 98.5%. الـSLA هو الاتفاق مع المستفيد وتبعات الإخلال بيه.

### Try it yourself

حدّد 3 مؤشرات تفرق بين يوم هادي وفشل سحب.

<details>
<summary>Show walkthrough</summary>

راقب آخر وقت مصدر، عدد الملفات مقابل المتوقع، ومقارنة عدد الطلبات بالمصدر لنفس الفترة. صفر متطابق مع مصدر حديث ومكتمل ممكن يكون صحيح.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 02](../../Quizzes/02.md) · [Module assignment · 01](../../Assignments/01.md)

[← 06](../../Lectures/06-batch-and-streaming/README.md) · [All sessions](../../README.md) · [08 →](../../Lectures/08-python-types-and-operators/README.md)
