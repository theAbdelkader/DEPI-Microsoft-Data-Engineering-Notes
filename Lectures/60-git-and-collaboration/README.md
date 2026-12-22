# 60 · Git and Collaboration

Deployment and DevOps　/　[← 59](../../Lectures/59-identity-governance-and-cost/README.md) · [All sessions](../../README.md) · [61 →](../../Lectures/61-docker-images-and-containers/README.md)

## إزاي أرجع لتعديل محدد بوّظ قيمة الإيراد؟

Git بيحفظ نسخ محلية مرتبطة بـCommits وGitHub بيستضيف المستودع. Working Tree للتعديلات وStaging لاختيار الجزء اللي هيدخل في Commit. Branch بيفصل تجربة وPull Request بيعرضها للمراجعة.

### مثال

ابدأ بـgit status ثم git diff وراجع git diff --staged بعد الإضافة. لو اتنين عدلوا شرط paid بشكل مختلف، حسم التعارض لازم يبقى على تعريف العمل وباختبار يغطي الحالتين.

### ملفات التطبيق

[practice.md](practice.md)

### جرّب بنفسك

قسّم تغيير تعريف KPI مع تنسيق وثائق غير مرتبط إلى مراجعات مفهومة.

[Quiz 60](../../Quizzes/60.md) · [Assignment 60](../../Assignments/60.md) · [Lab setup](../../START.md)

[← 59](../../Lectures/59-identity-governance-and-cost/README.md) · [All sessions](../../README.md) · [61 →](../../Lectures/61-docker-images-and-containers/README.md)
