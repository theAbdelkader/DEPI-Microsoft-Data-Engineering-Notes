# 40 · Validation and Reconciliation

Data Pipelines　/　[← 39](../../Lectures/39-incremental-loads-and-cdc/README.md) · [All sessions](../../README.md) · [41 →](../../Lectures/41-talend-jobs/README.md)

## وصل 1000 صف واتكتب 997. التلاتة الباقيين راحوا فين؟

بحدد قواعد على مستوى الصف والدفعة. Rejected Rows بتحتفظ بالمرجع والسبب. Reconciliation مقارنة المصدر بالناتج لنفس النطاق. Schema Drift تغيير أعمدة أو أنواع. بميّز بين عمود اختياري جديد واختفاء مفتاح مطلوب.

### مثال

1000 صف = 990 مقبول + 7 مكرر مستبعد + 3 مرفوض لو الفئات منفصلة. في Upsert عدد المقبول مش لازم يساوي الزيادة في حجم الجدول. قارن المبالغ والمفاتيح كمان.

### ملفات التطبيق

[practice.py](practice.py)

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على بيانات التدريب.

```text
missing Counter({'105': 1}) extra Counter({'102': 1})
```

### جرّب بنفسك

اكتب فحوصات تمنع نشر ملف ناقص فيه صف مكرر وآخر مفقود بنفس السعر.

[Quiz 40](../../Quizzes/40.md) · [Assignment 40](../../Assignments/40.md) · [Lab setup](../../START.md)

[← 39](../../Lectures/39-incremental-loads-and-cdc/README.md) · [All sessions](../../README.md) · [41 →](../../Lectures/41-talend-jobs/README.md)
