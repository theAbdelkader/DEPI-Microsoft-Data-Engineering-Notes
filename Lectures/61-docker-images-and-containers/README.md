# 61 · Docker Images and Containers

Deployment and DevOps　/　[← 60](../../Lectures/60-git-and-collaboration/README.md) · [All sessions](../../README.md) · [62 →](../../Lectures/62-docker-compose-and-networking/README.md)

## إيه اللي بيفضل بعد ما الـContainer تتمسح؟

Image قالب بطبقات وContainer نسخة تشغيل ليها طبقة كتابة خاصة. Dockerfile تعليمات البناء. COPY ينقل ملفات أثناء البناء وCMD أمر التشغيل الافتراضي. الـContainer بيشارك نواة بيئة تشغيل الحاويات بعكس VM بنظام ضيف مستقل.

### مثال

في اللاب هننسخ سكربت CSV بسيط. شغّل نفس الـImage مرتين وقارن 280. لو عدّلت السكربت المحلي بعد البناء، النسخة المنسوخة داخل الـImage هتفضل قديمة لحد إعادة البناء.

### Docker Desktop · من داخل فولدر الجلسة

```powershell
docker build -t depi-total:lab .
docker run --rm depi-total:lab
```

أول تشغيل بيحتاج اتصال لسحب الصورة. المتوقع 280. الخيار --rm بيشيل حاوية التجربة بعد انتهاء الأمر وبيسيب الـImage.

### ملفات التطبيق

[Dockerfile](Dockerfile) · [orders.csv](orders.csv) · [total.py](total.py)

### جرّب بنفسك

شغّل اللاب مرتين وغيّر 120 إلى 130 في نسخة التدريب ثم جرّب قبل وبعد إعادة البناء.

[Quiz 61](../../Quizzes/61.md) · [Assignment 61](../../Assignments/61.md) · [Lab setup](../../START.md)

[← 60](../../Lectures/60-git-and-collaboration/README.md) · [All sessions](../../README.md) · [62 →](../../Lectures/62-docker-compose-and-networking/README.md)
