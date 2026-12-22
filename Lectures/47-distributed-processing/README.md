# 47 · Distributed Processing

Big Data Processing　/　[← 46](../../Lectures/46-pipeline-failures-and-monitoring/README.md) · [All sessions](../../README.md) · [48 →](../../Lectures/48-spark-architecture/README.md)

## إمتى أضيف جهاز تاني وإمتى أكبر الجهاز الحالي؟

Volume وVelocity وVariety وVeracity وValue زوايا تقييم حجم وسرعة وتنوع وثقة وقيمة الـData. Vertical Scaling تكبير جهاز، Horizontal إضافة أجهزة. التوازي ممكن جوه جهاز واحد والتوزيع بيضيف اتصال بين الأجهزة.

## Measure the bottleneck

لو 4 Workers خلصوا شغلهم في 3 و3 و4 و18 دقيقة، نهاية المرحلة بعد 18. متوسط الزمن 7 دقايق بس محدش هيشوف النتيجة وقتها لأن المرحلة اللي بعدها مستنية الأجزاء كلها. هنا أسأل هل الجزء الأخير فيه داتا أكتر ولا الجهاز أبطأ؟

قارن عدد الـRows وحجم الـBytes وزمن القراءة في كل جزء. لو الـRows متساوية والـBytes مختلفة ممكن عمود JSON طويل هو السبب. لو الحجم متساوي راجع سرعة الـDisk أو وقت انتظار الشبكة. إضافة أجهزة مش هتقسم تلقائي مهمة واحدة ضخمة.

في مثال تاني مصدر بيقدر يطلع 100 MB في الثانية و4 Workers كل واحد يقدر يقرا 60. أقصى نقل إجمالي من المصدر 100. قبل ما تدفع في Worker خامس، جرّب تقسيم القراءة على مصادر مستقلة لو التصميم بيسمح أو قلل الـColumns المطلوبة.

### Worked example

لو شغل 100 ثانية منه 20 تسلسلي و80 قابل للتقسيم على 4، أفضل زمن نظري 40 ثانية قبل مصاريف النقل. قرب المعالجة من الـData يقلل حركة الشبكة لو التخزين محلي.

### Try it yourself

احسب زمن 120 ثانية منها 30 ثابتة والباقي على 3 عمال مع 8 ثواني نقل.

<details>
<summary>Show walkthrough</summary>

30 + 90/3 + 8 = 68 ثانية. التسريع حوالي 1.76 مرة، أقل من 3 بسبب الجزء الثابت والنقل.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 12](../../Quizzes/12.md) · [Module assignment · 08](../../Assignments/08.md)

[← 46](../../Lectures/46-pipeline-failures-and-monitoring/README.md) · [All sessions](../../README.md) · [48 →](../../Lectures/48-spark-architecture/README.md)
