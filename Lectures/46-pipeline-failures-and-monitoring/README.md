# 46 · Pipeline Failures and Monitoring

Data Pipelines　/　[← 45](../../Lectures/45-airflow-intervals-and-xcom/README.md) · [All sessions](../../README.md) · [47 →](../../Lectures/47-distributed-processing/README.md)

## أعيد المحاولة قد إيه وإمتى أوقف؟

Retry مناسب لخطأ مؤقت زي انقطاع الخدمة. خطأ ثابت زي عمود أساسي ناقص محتاج تدخل. Exponential Backoff بيزوّد الانتظار بين المحاولات. حط حد للمحاولات وسجّل السبب والمدة وعدد الصفوف.

### مثال

لو الكتابة نجحت وحفظ الـWatermark فشل، المحاولة الجاية هتشوف نفس البيانات. خلّي الدمج قابل للتكرار وثبّت نقطة التقدم بعد التأكد. لو الاتنين في نفس قاعدة البيانات ممكن معاملة واحدة تضمهم.

### جرّب بنفسك

صمّم تجربة فشل بعد الكتابة وقبل تحديث نقطة التقدم.

[Quiz 46](../../Quizzes/46.md) · [Assignment 46](../../Assignments/46.md) · [Lab setup](../../START.md)

[← 45](../../Lectures/45-airflow-intervals-and-xcom/README.md) · [All sessions](../../README.md) · [47 →](../../Lectures/47-distributed-processing/README.md)
