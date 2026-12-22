# 11 · Functions and Errors

Programming Essentials　/　[← 10](../../Lectures/10-collections-and-complexity/README.md) · [All sessions](../../README.md) · [12 →](../../Lectures/12-classes-and-objects/README.md)

## أرجّع صفر لو تحويل المبلغ فشل؟

الدالة بتاخد Parameters وقت التعريف وArguments وقت النداء. return بيرجّع نتيجة يقدر كود تاني يستخدمها. الاستثناء Exception بيسمح أفصل البيانات التالفة عن المسار الطبيعي. بمسك الخطأ المتوقع بس.

### مثال

لو كتبت int('bad') هيطلع ValueError. صف فيه خطأ ممكن يتعزل، إنما غياب عمود المبلغ من الملف كله سبب لإيقاف الدفعة Fail Fast. ‎*args بيجمع معاملات موضعية و**kwargs بيجمع المسماة.

### ملفات التطبيق

[practice.py](practice.py)

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على بيانات التدريب.

```text
12
invalid row 2
0
```

### جرّب بنفسك

صمّم دالة تستقبل 12 وbad و0 كنصوص وتفصل المرفوضات.

[Quiz 11](../../Quizzes/11.md) · [Assignment 11](../../Assignments/11.md) · [Lab setup](../../START.md)

[← 10](../../Lectures/10-collections-and-complexity/README.md) · [All sessions](../../README.md) · [12 →](../../Lectures/12-classes-and-objects/README.md)
