# 60 · Git and Collaboration

Deployment and DevOps　/　[← 59](../../Lectures/59-identity-governance-and-cost/README.md) · [All sessions](../../README.md) · [61 →](../../Lectures/61-docker-images-and-containers/README.md)

## إزاي أرجع لتعديل محدد بوّظ قيمة الإيراد؟

Git بيحفظ نسخ محلية مرتبطة بـCommits وGitHub بيستضيف المستودع. Working Tree للتعديلات وStaging لاختيار الجزء اللي هيدخل في Commit. Branch بيفصل تجربة وPull Request بيعرضها للمراجعة.

## Why Git says there is nothing to commit

خلينا نمسك مشكلة بتحصل فعلًا على Windows. نزلت ZIP، فكّيته، وعندك كمان Clone من نفس الريبو في مكان تاني. فتحت README في VS Code، عدلت وحفظت، وبعدين فتحت PowerShell وعملت git status. الرد working tree clean. قبل ما تفكر إن Git مش شغال، عندك احتمال كبير إن البرنامجين شايفين نسختين مختلفتين من نفس الاسم.

في PowerShell جوه الـRepo جرّب الأوامر دي. كلها بتقرأ الحالة اللي عندك.

```powershell
Get-Location
git rev-parse --show-toplevel
git branch --show-current
git remote -v
git status --short
Resolve-Path .\README.md
```

اطلع بالمسار الأخير وقارنه بالمسار اللي بيظهر في VS Code لما تنسخ Path الملف المفتوح. لو الاتنين مختلفين، نقل المحتوى للملف المتتبع هو اللي هيعمل تعديل. لو نفس المسار، بص هل حفظت فعلاً وهل المحتوى بعد الحفظ مختلف عن آخر نسخة. تغيير نهاية السطر من LF لـCRLF ممكن يتعامل معاه Git كجزء من سياسة التطبيع حسب الإعدادات، فمتستخدمش عدد الـWarnings كدليل على إن عندك تغييرات.

### Three places for one line

افترض إن آخر Commit فيها total=280. غيرت القيمة لـ290 وعملت git add. بعدها عدّلتها لـ300 ونسيت تضيف تاني. دلوقتي عندك 3 قيم مختلفة في نفس المشروع.

| Location | Value | How to inspect it |
|---|---:|---|
| HEAD | 280 | git show HEAD:metric.txt |
| Index | 290 | git show :metric.txt |
| Working tree | 300 | Get-Content metric.txt |

في المثال الافتراضي ده git diff بيقارن 290 و300، وgit diff --staged بيقارن 280 و290. لو عملت git commit بالطريقة العادية هتسجل 290 وتسيب 300 في الملف عندك. جرّب في فولدر جديد للتمرين، مش محتاج تعمل Push للتجربة.

### What makes a useful commit?

لو بتصلّح Bug في حساب نسبة الدفع، الـQuery وTest يوضح الحالة اللي كانت بتفشل ممكن يبقوا في Commit واحدة لأنهم بيعالجوا نفس السبب. لو كمان غيّرت تنسيق كل الـREADME، فصله بيسهّل على اللي بيراجع يشوف منطق التغيير. الهدف إن حد يقدر يرجع بعد شهر ويفهم القرار من الـDiff والرسالة. عدد الكوميتات لوحده مش مقياس لجودة الشغل.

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
