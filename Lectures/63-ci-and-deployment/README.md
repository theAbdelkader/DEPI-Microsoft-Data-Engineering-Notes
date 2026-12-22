# 63 · CI and Deployment

Deployment and DevOps　/　[← 62](../../Lectures/62-docker-compose-and-networking/README.md) · [All sessions](../../README.md) · [64 →](../../Lectures/64-ai-and-machine-learning/README.md)

## إزاي تغيير صغير في SQL ميوصلش للإنتاج وهو بيضاعف الإجمالي؟

CI بتشغل اختبارات عند تغيير الكود. Continuous Delivery بتجهز نسخة قابلة للنشر، وContinuous Deployment ممكن ينشر تلقائي بعد نجاح البوابات. افصل Dev وTest وProd ومرّر الإعدادات من البيئة.

## Read a CI failure

افتح ملف الـWorkflow من اللينك تحت. عند كل تشغيل فيه خطوات بتنزل الكود، تجهّز Python، تثبّت المكتبات وبعدها تشغل tools/check.py. لو التثبيت وقع قبل الاختبارات يبقى لسه معنديش دليل إن منطق الإيراد غلط.

اعمل تجربة محلية في نسخة تدريب. غيّر مبلغ طلب 101 من 120 إلى 130. الـCheck اللي متوقع 280 لازم يفشل لأن المجموع بقى 290. اسأل هل الـFixture اتغيرت بالغلط ولا ده تغيير مقصود في مثال التدريب؟ متغيّرش الرقم المتوقع لمجرد إنك عايز علامة خضرا.

لو هتغيّر اسم عمود بيقرأه أكتر من Job، ابدأ بإضافة الـColumn الجديد مع فترة توافق، انقل القراء، افحص إن النتايج ثابتة، وبعدين شيل القديم لما تضمن محدش معتمد عليه. رجوع الكود لوحده مش هيصلح Schema اتشالت.

### Worked example

اختبر 5 مفاتيح و280 إجمالي ورفض التكرار. Canary يبدأ بجزء محدود وBlue-Green بيجهز بيئتين للتحويل بينهم. Infrastructure as Code بيوصف الموارد بإعدادات قابلة للمراجعة.

[ملف GitHub Actions](../../.github/workflows/check.yml) بيشغّل [الفحص المحلي](../../tools/check.py) مع كل push وpull request لو Actions مفعّلة. راجع سطور assert عشان تعرف حدود التغطية. تغيير رقم في Data التدريب متوقع يوقف الفحص.

### Try it yourself

صمّم بوابة نشر لو صف بقيمة 80 اتكرر مكان صف بنفس المبلغ.

<details>
<summary>Show walkthrough</summary>

قارن مجموعات المفاتيح وتفردها مع المجموع. امنع النشر عند المخالفة، احتفظ بالإصدار السابق وراجع نتائج إعادة تشغيل النطاق.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 15](../../Quizzes/15.md) · [Module assignment · 10](../../Assignments/10.md)

[← 62](../../Lectures/62-docker-compose-and-networking/README.md) · [All sessions](../../README.md) · [64 →](../../Lectures/64-ai-and-machine-learning/README.md)
