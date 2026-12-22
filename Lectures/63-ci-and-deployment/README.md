# 63 · CI and Deployment

Deployment and DevOps　/　[← 62](../../Lectures/62-docker-compose-and-networking/README.md) · [All sessions](../../README.md) · [64 →](../../Lectures/64-ai-and-machine-learning/README.md)

## إزاي تغيير صغير في SQL ميوصلش للإنتاج وهو بيضاعف الإجمالي؟

CI بتشغل اختبارات عند تغيير الكود. Continuous Delivery بتجهز نسخة قابلة للنشر، وContinuous Deployment ممكن ينشر تلقائي بعد نجاح البوابات. افصل Dev وTest وProd ومرّر الإعدادات من البيئة.

### مثال

اختبر 5 مفاتيح و280 إجمالي ورفض التكرار. Canary يبدأ بجزء محدود وBlue-Green بيجهز بيئتين للتحويل بينهم. Infrastructure as Code بيوصف الموارد بإعدادات قابلة للمراجعة.

[ملف GitHub Actions](../../.github/workflows/check.yml) بيشغّل [الفحص المحلي](../../tools/check.py) مع كل push وpull request لو Actions مفعّلة. راجع سطور assert عشان تعرف حدود التغطية. تغيير رقم في بيانات التدريب متوقع يوقف الفحص.

### جرّب بنفسك

صمّم بوابة نشر لو صف بقيمة 80 اتكرر مكان صف بنفس المبلغ.

[Quiz 63](../../Quizzes/63.md) · [Assignment 63](../../Assignments/63.md) · [Lab setup](../../START.md)

[← 62](../../Lectures/62-docker-compose-and-networking/README.md) · [All sessions](../../README.md) · [64 →](../../Lectures/64-ai-and-machine-learning/README.md)
