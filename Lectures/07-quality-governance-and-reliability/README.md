# 07 · Quality Governance and Reliability

Data Engineering Fundamentals　/　[← 06](../../Lectures/06-batch-and-streaming/README.md) · [All sessions](../../README.md) · [08 →](../../Lectures/08-python-types-and-operators/README.md)

## الـPipeline أخضر بس الإيراد صفر، أثق فيه؟

Data Profiling يعني أستكشف القيم وتوزيعها قبل فرض قواعد. بفحص Completeness وUniqueness وValidity وFreshness. الـLineage بيربط الناتج بالمصدر، والـCatalog مكان للبحث عن وصف البيانات ومالكها وصلاحياتها.

### مثال

لو هدفنا SLO إن 99% من الدفعات تتنشر في ميعادها، الـSLI هو النسبة الفعلية. من 200 دفعة اتأخر 3 يبقى 98.5%. الـSLA هو الاتفاق مع المستفيد وتبعات الإخلال بيه.

### جرّب بنفسك

حدّد 3 مؤشرات تفرق بين يوم هادي وفشل سحب.

[Quiz 07](../../Quizzes/07.md) · [Assignment 07](../../Assignments/07.md) · [Lab setup](../../START.md)

[← 06](../../Lectures/06-batch-and-streaming/README.md) · [All sessions](../../README.md) · [08 →](../../Lectures/08-python-types-and-operators/README.md)
