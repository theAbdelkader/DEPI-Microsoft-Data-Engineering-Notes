# 48 · Spark Architecture

Big Data Processing　/　[← 47](../../Lectures/47-distributed-processing/README.md) · [All sessions](../../README.md) · [49 →](../../Lectures/49-spark-execution-and-tuning/README.md)

## مين بيقرر تقسيم الشغل في Spark ومين بينفّذه؟

Driver بيبني خطة وينسّق المهام، Cluster Manager بيوفر موارد وExecutors بتشغل Tasks وتخزّن Data مؤقتة. Partition جزء منطقي من الـData. في Stage واحدة غالبًا فيه Task لكل جزء للمعالجة.

## Trace an aggregation across a cluster

افترض إن ملف المبيعات اتقسم لـ3 Partitions. الـDriver عنده وصف العمليات، وكل Task هتشوف شوية Rows. عايز إجمالي كل مدينة. أول سؤال هل محتاج أنقل كل عملية بيع على الشبكة؟ لو SUM، أقدر أبدأ محليًا.

| Partition | Input rows | Local result |
|---|---|---|
| P0 | Cairo 10, Cairo 15, Giza 5 | Cairo 25, Giza 5 |
| P1 | Giza 12, Giza 8 | Giza 20 |
| P2 | Cairo 7, Giza 3 | Cairo 7, Giza 3 |

بعد التجميع الجزئي عندي للقاهرة 25 و7، وللجيزة 5 و20 و3. اللي هيحسب إجمالي القاهرة محتاج يستقبل الاتنين، واللي هيحسب الجيزة محتاج التلاتة. النتيجة 32 و28. في المثال وفرنا نقل قيمتين بس لأن العينة صغيرة. لو كل جزء فيه مليون عملية لمدينتين هتقدر تشوف ليه تقليل الـData قبل الـShuffle ممكن يفرق جدًا.

### Who does what?

الـDriver بينظم الشغل ويحدد مين جاهز. الـCluster Manager بيوفر موارد للتطبيق. الـExecutors بيشغلوا الـTasks على الأجزاء. لو Task في الجزء التالت وقعت ونعرف نعيد حسابها من نفس المدخلات، ممكن نعيد الجزء ده. لكن لو ملفات وسيطة على جهاز اتفقدت، ممكن نحتاج نرجع لمرحلة أقدم. عشان كده مش كل Retry تكلفتها نفس الوقت.

الـPartition مش مرادف للـExecutor. جهاز عليه Executor واحد ممكن ينفذ مهام لأجزاء كتير ورا بعض. ولو عدد الأجزاء أقل من أماكن التنفيذ، فيه موارد هتقعد مستنية. ولو عندي عدد ضخم من الأجزاء الصغيرة، تكلفة جدولة المهام نفسها ممكن تكبر.

### What should reach the driver?

لو آخر النتيجة مدينتين، إرجاع صفين للعرض سهل. لكن لو بدل المدينة استخدمت Customer ID والعدد ملايين، حجم النتيجة بقى مختلف. عشان تشوف عينة خليك في عرض محدود، وعشان تسلّم كل النتائج اكتبها من العمال لتخزين مناسب. افتكر إن الـDriver جهاز بذاكرة محدودة حتى لو مجموع ذاكرات الـExecutors كبير.

## Jobs stages and tasks

خلّينا نمشي من أول ما تطلب نتيجة. الـDriver بيستقبل الخطوات وبيكوّن خطة. لما تطلب Action ممكن يتعمل Job أو أكتر. عند حدود نقل الـData بين الأجزاء، الشغل بيتقسم Stages وكل Stage فيها Tasks بتتعامل مع الـPartitions.

افترض عندي 8 أجزاء مدخلات وعايز إجمالي كل مدينة. كل جزء يقدر يفلتر ويحسب مجموع محلي. عشان القاهرة اللي في جزء 1 تتجمع مع القاهرة اللي في جزء 8 محتاج أنقل النتائج لنفس المكان. بعد الـShuffle عدد أجزاء النتيجة مش لازم يبقى 8.

لو كل Executor عنده مكانين لمهمتين وعندي 3 Executors، عندي 6 أماكن متاحة بافتراض إن مفيش شغل تاني. أول 8 مهام محتاجين موجتين على الأقل. الـDriver مش محتاج يسحب كل الفواتير عنده لمجرد إنه عايز ينسق الحساب.

### Worked example

RDD مجموعة موزعة منخفضة المستوى. DataFrame Table بـSchema يسمح بتحسين الخطة. Dataset بواجهة typed في Scala وJava. PySpark بيستخدم DataFrames. جمع كل الناتج بـcollect ممكن يضغط ذاكرة الـDriver.

```mermaid
flowchart TD
    A[Driver] --> B[Cluster manager]
    B --> C[Executor 1]
    B --> D[Executor 2]
    C --> E[Task 1]
    D --> F[Task 2]
```

### Try it yourself

توقع أثر فشل Executor شايل Partition ناتجة من تحويلات قابلة للإعادة.

<details>
<summary>Show walkthrough</summary>

ممكن إعادة بناء الجزء من سلسلة التحويلات ومصدر متاح. ده مش ضمان لاستعادة أثر خارجي اتكتب مرتين، فلازم كتابة قابلة للإعادة.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 12](../../Quizzes/12.md) · [Module assignment · 08](../../Assignments/08.md)

[← 47](../../Lectures/47-distributed-processing/README.md) · [All sessions](../../README.md) · [49 →](../../Lectures/49-spark-execution-and-tuning/README.md)
