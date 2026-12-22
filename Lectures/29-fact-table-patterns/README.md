# 29 · Fact Table Patterns

Data Warehousing　/　[← 28](../../Lectures/28-star-and-snowflake/README.md) · [All sessions](../../README.md) · [30 →](../../Lectures/30-scd-and-olap/README.md)

## تقرير مخزون آخر الشهر ينفع يتبني زي سجل البيع؟

Transactional بيسجل كل حركة. Periodic Snapshot بيسجل الحالة كل فترة حتى لو مفيش حركة. Accumulating Snapshot صف بيتحدث مع مراحل عملية ممتدة. Factless Fact بيسجل حدوث علاقة أو حدث من غير مقياس رقمي.

### مثال

طلب اتعمل يوم 1 واتشحن 3 واتسلم 6. صف متابعة واحد بثلاث تواريخ يسهّل حساب 5 أيام. لو محتاج كل محاولات التوصيل احتفظ كمان بجدول أحداث منفصل.

### جرّب بنفسك

اختار نوع Fact لحضور محاضرة ورصيد ليلي وتاريخ حالة تذكرة حتى الإغلاق.

[Quiz 29](../../Quizzes/29.md) · [Assignment 29](../../Assignments/29.md) · [Lab setup](../../START.md)

[← 28](../../Lectures/28-star-and-snowflake/README.md) · [All sessions](../../README.md) · [30 →](../../Lectures/30-scd-and-olap/README.md)
