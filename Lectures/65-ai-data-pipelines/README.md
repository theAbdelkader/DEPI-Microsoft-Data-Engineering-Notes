# 65 · AI Data Pipelines

AI for Data Engineers　/　[← 64](../../Lectures/64-ai-and-machine-learning/README.md) · [All sessions](../../README.md) · [66 →](../../Lectures/66-responsible-ai-and-retrieval/README.md)

## هل جدول تدريب النهارده ينفع يعيد نفس تجربة الشهر اللي فات؟

بثبّت نسخة المصدر ومنطق استخراج الـFeatures ووقت القطع وتقسيم التدريب والاختبار. Data Drift تغيير في توزيع المدخلات. Training-serving skew اختلاف تجهيز الخصائص بين التدريب والتشغيل.

### مثال

لو الموديل بيدخل له إنفاق آخر 30 يوم، احسب لكل طلب الفترة من t ناقص 30 يوم لحد قبل t. في الإنتاج استخدم نفس العملة والتوقيت وتعريف المدفوع. اختبر مخرجات الكود المقترح بالـAI ببيانات مصغرة.

### ملفات التطبيق

[practice.py](practice.py)

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على بيانات التدريب.

```text
120
```

### جرّب بنفسك

احسب إنفاق العميل 1 قبل طلب 105 ببيانات المثال واشرح إدخال الطلب الحالي.

[Quiz 65](../../Quizzes/65.md) · [Assignment 65](../../Assignments/65.md) · [Lab setup](../../START.md)

[← 64](../../Lectures/64-ai-and-machine-learning/README.md) · [All sessions](../../README.md) · [66 →](../../Lectures/66-responsible-ai-and-retrieval/README.md)
