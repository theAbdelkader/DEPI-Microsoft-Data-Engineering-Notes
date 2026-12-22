# 50 · File Formats and Lake Tables

Big Data Processing　/　[← 49](../../Lectures/49-spark-execution-and-tuning/README.md) · [All sessions](../../README.md) · [51 →](../../Lectures/51-kafka-fundamentals/README.md)

## لو هقرأ عمودين من مية كل يوم، أختار صيغة إيه؟

CSV نص صفّي، JSON مرن للتداخل، Avro تسلسل صفوف مع Schema، وParquet وORC تخزين عمودي. Column Pruning بيقرأ الـColumns المطلوبة وPartition Pruning بيتخطى أجزاء حسب فلتر زي التاريخ.

## Read less data

عندك سنة من ملفات المبيعات وعايز 3 أعمدة من يوم واحد. أول مكسب من تنظيم الفولدرات حسب التاريخ، فتقدر تستبعد أيام كاملة. تاني مكسب من توزيع الـColumns جوه Parquet. تالت مكسب محتمل من إحصاءات المجموعات اللي تساعد تستبعد أجزاء جوه الملف.

لو الـDataset فيها 365 يوم والتقرير بيقرأ آخر 7 بس، نظريًا محتاج 7 على 365 من الأيام. مش معنى كده إن حجم القراءة بنفس النسبة بالظبط لأن حجم كل يوم مختلف، والضغط والـMetadata ليهم تكلفة. قيس الـBytes المقروءة فعلًا.

لو كل دقيقة بتكتب ملف صغير يبقى عندك 1440 ملف يوميًا. تكلفة فتحهم وTableتهم ممكن تبقى أكبر من الحساب نفسه. الـCompaction بيجمع ملفات أصغر في عدد أقل مع الحفاظ على المحتوى. اتأكد إن اللي بيقرأ مش شايف النسختين وقت التبديل.

### Worked example

Delta Lake بيضيف سجل معاملات وإدارة نسخ على ملفات Parquet. تقسيم الـData حسب كل order_id ممكن يولد ملفات صغيرة كتير وتكلفة فتح عالية. اختار بعد متوسط التنوّع مرتبط بالQueries.

### Try it yourself

صمّم مسار لتقرير إيراد يومي وقراءة شهر كامل.

<details>
<summary>Show walkthrough</summary>

قسّم حسب يوم لو حجم اليوم مناسب أو شهر لو صغير. خزن Parquet واقرأ اليوم والمبلغ والحالة. راقب عدد الملفات وحجمها قبل زيادة التقسيم.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 12](../../Quizzes/12.md) · [Module assignment · 08](../../Assignments/08.md)

[← 49](../../Lectures/49-spark-execution-and-tuning/README.md) · [All sessions](../../README.md) · [51 →](../../Lectures/51-kafka-fundamentals/README.md)
