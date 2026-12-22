# 61 · Docker Images and Containers

Deployment and DevOps　/　[← 60](../../Lectures/60-git-and-collaboration/README.md) · [All sessions](../../README.md) · [62 →](../../Lectures/62-docker-compose-and-networking/README.md)

## إيه اللي بيفضل بعد ما الـContainer تتمسح؟

Image قالب بطبقات وContainer نسخة تشغيل ليها طبقة كتابة خاصة. Dockerfile تعليمات البناء. COPY ينقل ملفات أثناء البناء وCMD أمر التشغيل الافتراضي. الـContainer بيشارك نواة بيئة تشغيل الحاويات بعكس VM بنظام ضيف مستقل.

## Build once run twice

افتح الـDockerfile في الفولدر. FROM بتحدد صورة نبدأ منها. WORKDIR بيظبط المسار جوه الـImage. COPY بتنقل الملفين من الـBuild Context، يعني المجلد اللي بعتّه وقت البناء. USER بيحدد الهوية اللي هتشغل السكربت وCMD الأمر الافتراضي.

في docker build النقطة الأخيرة معناها استخدم المجلد الحالي كـContext. لو وقفت في جذر المشروع بدل فولدر المحاضرة ممكن الأمر يدور على Dockerfile في المكان الغلط أو COPY تلاقي مسارات مختلفة. شوف مكانك قبل ما تحاول تصلح الكود.

لما تعدّل orders.csv على جهازك، الـContainer اللي طالعة من نفس الصورة هتقرأ النسخة اللي وقت البناء. ده مفيد لتجربة ثابتة. لو الملف بيتغير كل ساعة خليه Input خارجي بـBind Mount للقراءة بدل ما تعيد بناء الصورة مع كل دفعة.

### Worked example

في اللاب هننسخ سكربت CSV بسيط. شغّل نفس الـImage مرتين وقارن 280. لو عدّلت السكربت المحلي بعد البناء، النسخة المنسوخة داخل الـImage هتفضل قديمة لحد إعادة البناء.

### Docker Desktop · من داخل فولدر الجلسة

```powershell
docker build -t depi-total:lab .
docker run --rm depi-total:lab
```

أول تشغيل بيحتاج اتصال لسحب الصورة. المتوقع 280. الخيار --rm بيشيل حاوية التجربة بعد انتهاء الأمر وبيسيب الـImage.

### Lab files

[Dockerfile](Dockerfile) · [orders.csv](orders.csv) · [total.py](total.py)

```dockerfile
FROM python:3.12-slim
WORKDIR /lab
COPY orders.csv total.py ./
USER 10001
CMD ["python","total.py"]
```

### Try it yourself

شغّل اللاب مرتين وغيّر 120 إلى 130 في نسخة التدريب ثم جرّب قبل وبعد إعادة البناء.

<details>
<summary>Show walkthrough</summary>

قبل البناء تاني الناتج 280 لأن الملفات اتنسخت وقت البناء. بعده 290. رجّع نسخة الـData الأصلية للتجارب التالية.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 15](../../Quizzes/15.md) · [Module assignment · 10](../../Assignments/10.md)

[← 60](../../Lectures/60-git-and-collaboration/README.md) · [All sessions](../../README.md) · [62 →](../../Lectures/62-docker-compose-and-networking/README.md)
