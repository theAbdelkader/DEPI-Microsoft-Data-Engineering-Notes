# 27 · Grain and Measures

Data Warehousing　/　[← 26](../../Lectures/26-warehouse-architecture/README.md) · [All sessions](../../README.md) · [28 →](../../Lectures/28-star-and-snowflake/README.md)

## كل صف في جدول المبيعات بيمثل إيه بالظبط؟

الـGrain جملة بتحدد معنى الصف قبل اختيار الأعمدة. الـFact بيسجل حدث أو قياس، والـDimensions بتوصف مين وإمتى وفين. اختار العملية ثم المستوى ثم الأبعاد ثم المقاييس المتوافقة معاه.

### مثال

قيمة السطر Additive تتجمع، رصيد آخر اليوم Semi-additive يتجمع عبر الحسابات في نفس اللحظة، والنسبة Non-additive. متوسط سعر الوحدة الصحيح إجمالي الإيراد على إجمالي الوحدات.

### جرّب بنفسك

وزع شحن 12 على سطرين قيمتهم 100 و20 بنسبة القيمة وتحقق من الناتج.

[Quiz 27](../../Quizzes/27.md) · [Assignment 27](../../Assignments/27.md) · [Lab setup](../../START.md)

[← 26](../../Lectures/26-warehouse-architecture/README.md) · [All sessions](../../README.md) · [28 →](../../Lectures/28-star-and-snowflake/README.md)
