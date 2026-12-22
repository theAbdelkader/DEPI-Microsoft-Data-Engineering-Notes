# 49 · Spark Execution and Tuning

Big Data Processing　/　[← 48](../../Lectures/48-spark-architecture/README.md) · [All sessions](../../README.md) · [50 →](../../Lectures/50-file-formats-and-lake-tables/README.md)

## ليه filter بيخلص بسرعة وأول show بياخد وقت؟

Transformations بتبني الخطة بشكل Lazy. Action زي show بيطلب ناتج. Narrow تحويل محلي زي فلتر، وWide زي تجميع بمفتاح غالبًا محتاج Shuffle لنقل الـData. الـShuffle ممكن يفصل Stages.

## Why the first action feels expensive

افترض إنك كتبت سلسلة أوامر بتقرأ ملفات، تختار 3 أعمدة، تفلتر paid، تضم أسماء المنتجات وبعدين تجمع المبلغ. كل سطر خلص بسرعة، وأول ما طلبت عرض النتيجة لقيت نفسك مستني. في Spark جزء كبير من اللي بتكتبه بيوصف transformations. الـAction هي اللي بتطلب إن النتيجة تبقى متاحة فعليًا. بعض الخطوات زي اكتشاف Schema ممكن تحتاج قراءة قبل كده، فمتعتبرش كل حاجة صفر تكلفة لحد العرض.

تخيل عندك سؤالين. الأول إجمالي المبيعات لكل فرع والتاني أعلى 10 منتجات. الاتنين بيبدأوا من نفس بيانات التنظيف. من غير إعادة استخدام، ممكن جزء مشترك يتنفذ أكتر من مرة. هل أعمل cache للـData كلها؟ الأول أشوف حجم اللي مشترك فعلًا. لو محتاج 4 أعمدة من 80 وثلث أيام الشهر، ممكن أحفظ الجزء الصغير بعد التصفية.

### Estimate the break-even point

خلّي إعادة تجهيز الـData بتاخد 40 ثانية، وتخزينها أول مرة بيضيف 12، والقراءة المخزنة بتاخد 5. لو هستخدمها مرة، دفعت 52 بدل 40. لو هستخدمها مرتين، هتدفع 40 + 12 + 5 = 57 بدل 80. تجاهلنا وقت التجميع النهائي لأنه مشترك في الحالتين. لو الذاكرة مش كفاية والأجزاء بتتطرد قبل الاستخدام، التوفير النظري ممكن يختفي.

### Separate skew from a slow cluster

افترض إن 99 Task خلصوا في 5 ثواني وواحدة فضلت دقيقتين. قبل ما تكبّر الـCluster، قارن عدد الـRows في الجزء ده بالباقي. لو كل القيم الناقصة متحوّلة لكود عميل واحد اسمه unknown، ممكن تكون صنعت مفتاح ضخم بنفسك. في تقرير المبيعات حسب العميل، محتاج تتفق هتعرض المجهول كمجموعة منفصلة ولا تعزله لحد المطابقة.

لو هتعمل تجميع على مرحلتين، جرّب تحسب على ورقة ليه SUM ينفع يتجمع تاني، وليه متوسط المتوسطات ممكن يطلع غلط. المثال الاختياري في الصفحة بيكتفي بعينة محلية صغيرة عشان تشوف شكل الـDataFrame من غير ما تحتاج تدير Cluster.

## Reduce movement

تخيّل كل Order فيها 40 عمود وأنا محتاج 3 بس. قبل ما أبعت Data بين الـExecutors أقدر أختار الـColumns المطلوبة وأفلتر الملغي. الـOptimizer ممكن يعمل جزء من ده أصلًا، عشان كده بشوف الخطة الفعلية قبل ما أقول إن ترتيب سطور الكود هو ترتيب التنفيذ.

في الـJoin بين مليار Order ومرجع مدن صغير، Broadcast ممكن يخلي كل Executor عنده نسخة من المرجع. كده الطلبات الكبيرة ممكن تفضل مكانها. بس لو المرجع حجمه كبير بعد فك الضغط، النسخة على كل Executor هتضغط الـMemory، وقرار الـBroadcast محتاج قياس.

لو فيه مفتاح واحد واخد 90% من الـRows، مجرد زيادة عدد الأجزاء بنفس المفتاح مش هتفصل القيم المتساوية. في تجميع SUM ينفع أعمل مجموعات فرعية مؤقتة وأرجع أجمع النتائج. في AVG لازم أشيل Sum وCount لكل جزء.

### Worked example

لو 90% من الـRecords لمدينة واحدة، جزء واحد ممكن يتأخر بسبب Skew. Broadcast Join ممكن ينقل مرجع صغير لكل Executor بدل تحريك الـTable الكبير. cache ينفع مع إعادة الاستخدام وpersist يسمح بمستويات تخزين مختلفة.

المثال الوحيد الاختياري محتاج بيئة PySpark مع Java متوافقة. شغّل `python optional.py` من فولدر المحاضرة. القراءة النظرية كافية لباقي المسار.

### Lab files

[optional.py](optional.py)

```python
# Optional local demo for an existing PySpark + Java environment.
from pyspark.sql import SparkSession
spark = SparkSession.builder.master('local[1]').appName('paid').getOrCreate()
try:
    df = spark.createDataFrame([(1,120,'paid'),(2,80,'paid'),(1,40,'cancelled'),
                                (3,None,'pending'),(1,80,'paid')], ['customer_id','amount','status'])
    df.filter("status='paid'").groupBy('customer_id').sum('amount').orderBy('customer_id').show()
finally:
    spark.stop()
```

### Try it yourself

رتّب اختيار الـColumns وفلترة paid والتجميع والعرض. إيه المتوقع في المثال الاختياري؟

<details>
<summary>Show walkthrough</summary>

اختار customer_id وamount وstatus، فلتر paid واجمع حسب العميل، واعرض. العميل 1 يساوي 200 والعميل 2 يساوي 80. النقل المحتمل عند التجميع.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 12](../../Quizzes/12.md) · [Module assignment · 08](../../Assignments/08.md)

[← 48](../../Lectures/48-spark-architecture/README.md) · [All sessions](../../README.md) · [50 →](../../Lectures/50-file-formats-and-lake-tables/README.md)
