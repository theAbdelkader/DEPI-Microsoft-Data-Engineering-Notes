# 60 · Git and Collaboration

Deployment and DevOps　/　[← 59](../../Lectures/59-identity-governance-and-cost/README.md) · [All sessions](../../README.md) · [61 →](../../Lectures/61-docker-images-and-containers/README.md)

## إزاي أرجع لتعديل محدد بوّظ قيمة الإيراد؟

Git بيحفظ نسخ محلية مرتبطة بـCommits وGitHub بيستضيف المستودع. Working Tree للتعديلات وStaging لاختيار الجزء اللي هيدخل في Commit. Branch بيفصل تجربة وPull Request بيعرضها للمراجعة.

## Follow a file through Git

لو غيّرت README وحفظته، التغيير موجود في Working Tree. لما تعمل git add Git بيجهّز نسخة من المحتوى في الـIndex. لو رجعت عدلت تاني، التغيير التاني مش هيدخل تلقائي في الـCommit اللي بتعمله من الـIndex.

جرب في فولدر التدريب تكتب سطر A وتعمل add وبعدها تكتب B. git diff هيوريك B كفرق بين الملف والـIndex. git diff --staged هيوريك A مقارنة بآخر Commit. لو عملت commit بالطريقة العادية اللي هيتسجل هو A وهتفضل B عندك.

قبل الـPush راجع remote -v والفرع الحالي. لو لقيت nothing to commit وإنت متأكد إنك عدّلت، شوف git rev-parse --show-toplevel وقارنه بمكان الملف المفتوح في VS Code. ممكن تكون شغال في نسخة ZIP مختلفة عن نسخة الـGit.

### Worked example

ابدأ بـgit status ثم git diff وراجع git diff --staged بعد الإضافة. لو اتنين عدلوا شرط paid بشكل مختلف، حسم التعارض لازم يبقى على تعريف العمل وباختبار يغطي الحالتين.

### Lab files

[practice.md](practice.md)

### Try it yourself

قسّم تغيير تعريف KPI مع تنسيق وثائق غير مرتبط إلى مراجعات مفهومة.

<details>
<summary>Show walkthrough</summary>

اعمل Commit للمنطق مع اختبار يوضح التغيير، وCommit منفصل للتنسيق. راجع staged diff لكل واحدة وسجّل أثر التغيير على الأرقام.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 15](../../Quizzes/15.md) · [Module assignment · 10](../../Assignments/10.md)

[← 59](../../Lectures/59-identity-governance-and-cost/README.md) · [All sessions](../../README.md) · [61 →](../../Lectures/61-docker-images-and-containers/README.md)
