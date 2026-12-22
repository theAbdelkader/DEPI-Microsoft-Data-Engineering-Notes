# 34 · Cleaning with Pandas

Advanced Python　/　[← 33](../../Lectures/33-pandas-inspection/README.md) · [All sessions](../../README.md) · [35 →](../../Lectures/35-merge-and-groupby/README.md)

## أشيل الـDuplicates قبل ما أوحد شكل المعرفات؟

باحتفظ بنسخة raw وبعمل strip للنصوص وتوحيد حالة الحروف لو المعنى يسمح. to_numeric مع errors='coerce' بيحوّل التالف لناقص، فبسجل الصفوف اللي كانت موجودة وفشل تحويلها. التكرار بيتقاس على مفتاح واضح.

### مثال

المعرفان « A » و«A» ممكن يبقوا صف واحد بعد التنظيف. لو فيه نسختين مختلفتين، رتّب بـupdated_at ومعرّف حاسم قبل drop_duplicates. متفترضش إن آخر صف في الملف أحدث.

### ملفات التطبيق

[practice.py](practice.py)

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على بيانات التدريب.

```text
raw  value  invalid
0   15   15.0    False
1  bad    NaN     True
2         NaN    False
3    0    0.0    False
```

### جرّب بنفسك

افصل النصوص 15 وbad وفراغ و0 لرقم صحيح أو سبب رفض.

[Quiz 34](../../Quizzes/34.md) · [Assignment 34](../../Assignments/34.md) · [Lab setup](../../START.md)

[← 33](../../Lectures/33-pandas-inspection/README.md) · [All sessions](../../README.md) · [35 →](../../Lectures/35-merge-and-groupby/README.md)
