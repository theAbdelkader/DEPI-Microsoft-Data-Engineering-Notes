# 13 · REST APIs and JSON

Programming Essentials　/　[← 12](../../Lectures/12-classes-and-objects/README.md) · [All sessions](../../README.md) · [14 →](../../Lectures/14-relational-design/README.md)

## الـAPI رجّع 200، هل كده عندي كل الطلبات؟

GET للقراءة وPOST غالبًا لإنشاء مورد. كود 200 نجاح الطلب الحالي. JSON بيمثل objects وarrays. الـPagination بتقسم النتيجة لصفحات، وكل صفحة ممكن تديك cursor للتالية.

### مثال

استخرج customer.id من الكائن المتداخل، واحتفظ بـorder_id قبل تفكيك items. تابع next لحد ما يختفي. لو رجع 429 احترم مهلة الخدمة، وحط حد للمحاولات.

### ملفات التطبيق

[practice.py](practice.py)

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على بيانات التدريب.

```text
[1, 2, 3]
```

### جرّب بنفسك

اختبر صفحات [1,2] و[2,3] ثم cursor بيرجع لنفسه.

[Quiz 13](../../Quizzes/13.md) · [Assignment 13](../../Assignments/13.md) · [Lab setup](../../START.md)

[← 12](../../Lectures/12-classes-and-objects/README.md) · [All sessions](../../README.md) · [14 →](../../Lectures/14-relational-design/README.md)
