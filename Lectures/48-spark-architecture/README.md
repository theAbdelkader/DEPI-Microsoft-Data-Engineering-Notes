# 48 · Spark Architecture

Big Data Processing　/　[← 47](../../Lectures/47-distributed-processing/README.md) · [All sessions](../../README.md) · [49 →](../../Lectures/49-spark-execution-and-tuning/README.md)

## مين بيقرر تقسيم الشغل في Spark ومين بينفّذه؟

Driver بيبني خطة وينسّق المهام، Cluster Manager بيوفر موارد وExecutors بتشغل Tasks وتخزّن Data مؤقتة. Partition جزء منطقي من الـData. في Stage واحدة غالبًا فيه Task لكل جزء للمعالجة.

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
