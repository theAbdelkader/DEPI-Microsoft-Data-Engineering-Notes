# 41 · Talend Jobs

Data Pipelines　/　[← 40](../../Lectures/40-validation-and-reconciliation/README.md) · [All sessions](../../README.md) · [42 →](../../Lectures/42-talend-mapping/README.md)

## لما أفتح Talend أبدأ بالمكوّن ولا بشكل الصف؟

الـJob رسم تدفق. الـComponent خطوة، والـSchema أسماء الحقول وأنواعها. Metadata بتسمح بإعادة استعمال تعريف الملف والاتصال. Row Main بينقل صفوف وOnSubjobOk بيبدأ شغل تالي بعد نجاح الجزء السابق.

### مثال

في تدريب محلي استخدم tFileInputDelimited للملف مع Header=1 وفاصلة، ثم tMap لتحديد الحقول ثم tLogRow للمعاينة. اقرأ amount كنص الأول عشان تفرق بين الفراغ والنص التالف.

### جرّب بنفسك

صمّم Job يستقبل orders.csv ويعرض الخمس صفوف بشكل صحيح.

[Quiz 41](../../Quizzes/41.md) · [Assignment 41](../../Assignments/41.md) · [Lab setup](../../START.md)

[← 40](../../Lectures/40-validation-and-reconciliation/README.md) · [All sessions](../../README.md) · [42 →](../../Lectures/42-talend-mapping/README.md)
