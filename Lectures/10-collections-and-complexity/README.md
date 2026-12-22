# 10 · Collections and Complexity

Programming Essentials　/　[← 09](../../Lectures/09-conditions-and-loops/README.md) · [All sessions](../../README.md) · [11 →](../../Lectures/11-functions-and-errors/README.md)

## أعرف إزاي إن الـID اتكرر من غير ما ألف على كل اللي فات؟

List مرتبة وتسمح بالتكرار، tuple ثابتة البنية، set للقيم الفريدة، dict بيربط مفتاح بقيمة. البحث في list خطي O(n) وفي set متوسطه O(1) مقابل ذاكرة إضافية.

### مثال

في [101,102,101] خزّن كل ID بعد فحصه في seen. لما تشوف 101 تاني سجّله كنسخة. تحويل القائمة كلها لـset من البداية هيخفي مكان التكرار. الـStack آخر داخل أول خارج والـQueue العكس.

### ملفات التطبيق

[practice.py](practice.py)

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على بيانات التدريب.

```text
duplicate 101
```

### جرّب بنفسك

رجّع أول ظهور لكل ID بنفس ترتيب [3,1,3,2,1] واعرض المكرر مرة واحدة.

[Quiz 10](../../Quizzes/10.md) · [Assignment 10](../../Assignments/10.md) · [Lab setup](../../START.md)

[← 09](../../Lectures/09-conditions-and-loops/README.md) · [All sessions](../../README.md) · [11 →](../../Lectures/11-functions-and-errors/README.md)
