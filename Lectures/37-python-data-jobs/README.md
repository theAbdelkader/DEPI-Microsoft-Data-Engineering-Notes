# 37 · Python Data Jobs

Advanced Python　/　[← 36](../../Lectures/36-generators-and-files/README.md) · [All sessions](../../README.md) · [38 →](../../Lectures/38-etl-and-elt/README.md)

## السكربت اشتغل عندي. إزاي أعرف إنه آمن لو اتعاد؟

Idempotent يعني تكرار نفس الدفعة يسيب نفس الحالة المطلوبة. افصل التحويل عن الكتابة واختبره بـassert. استخدم معاملات وكتابة بمفتاح معروف. logging يسجل run_id وعدد الصفوف من غير أسرار.

### مثال

في اتصال قاعدة البيانات استخدم Parameters للقيم. bulk load زي COPY مناسب لحجم كبير وبعده تحقق ودمج. threads أو asyncio مناسبين لانتظار I/O وممكن تستخدم processes لحسابات CPU تقيلة بعد القياس.

### ملفات التطبيق

[practice.py](practice.py)

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على بيانات التدريب.

```text
(5, 280)
(5, 280)
```

### جرّب بنفسك

حمّل الطلبات مرتين بنفس المفتاح ثم غيّر مبلغ 101 إلى 130 واختبر التحديث.

[Quiz 37](../../Quizzes/37.md) · [Assignment 37](../../Assignments/37.md) · [Lab setup](../../START.md)

[← 36](../../Lectures/36-generators-and-files/README.md) · [All sessions](../../README.md) · [38 →](../../Lectures/38-etl-and-elt/README.md)
