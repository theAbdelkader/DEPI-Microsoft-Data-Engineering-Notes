# 12 · Classes and Objects

Programming Essentials　/　[← 11](../../Lectures/11-functions-and-errors/README.md) · [All sessions](../../README.md) · [13 →](../../Lectures/13-rest-apis-and-json/README.md)

## إزاي أشغل عدادين لملفين في نفس الوقت من غير تداخل؟

الـClass تعريف للسلوك والبيانات، والـObject نسخة مستقلة. ‎__init__ بيجهز الحالة وself بيرجع للنسخة الحالية. Encapsulation بتجمع التعديل وشرطه في method واحدة.

### مثال

لو كل عداد عنده self.errors خاص بيه، رفض صف في ملف A مش هيغيّر B. لو عرّفت قائمة mutable على مستوى الكلاس وبتعدلها، النسخ هتشارك نفس القائمة.

### ملفات التطبيق

[practice.py](practice.py)

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على بيانات التدريب.

```text
[104] []
```

### جرّب بنفسك

اعمل عداد يقبل قيم موجبة وصفر ويرفض السالب، وجرب نسختين.

[Quiz 12](../../Quizzes/12.md) · [Assignment 12](../../Assignments/12.md) · [Lab setup](../../START.md)

[← 11](../../Lectures/11-functions-and-errors/README.md) · [All sessions](../../README.md) · [13 →](../../Lectures/13-rest-apis-and-json/README.md)
