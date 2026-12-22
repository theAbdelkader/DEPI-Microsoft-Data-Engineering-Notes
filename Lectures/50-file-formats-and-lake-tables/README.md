# 50 · File Formats and Lake Tables

Big Data Processing　/　[← 49](../../Lectures/49-spark-execution-and-tuning/README.md) · [All sessions](../../README.md) · [51 →](../../Lectures/51-kafka-fundamentals/README.md)

## لو هقرأ عمودين من مية كل يوم، أختار صيغة إيه؟

CSV نص صفّي، JSON مرن للتداخل، Avro تسلسل صفوف مع Schema، وParquet وORC تخزين عمودي. Column Pruning بيقرأ الأعمدة المطلوبة وPartition Pruning بيتخطى أجزاء حسب فلتر زي التاريخ.

### مثال

Delta Lake بيضيف سجل معاملات وإدارة نسخ على ملفات Parquet. تقسيم البيانات حسب كل order_id ممكن يولد ملفات صغيرة كتير وتكلفة فتح عالية. اختار بعد متوسط التنوّع مرتبط بالاستعلامات.

### جرّب بنفسك

صمّم مسار لتقرير إيراد يومي وقراءة شهر كامل.

[Quiz 50](../../Quizzes/50.md) · [Assignment 50](../../Assignments/50.md) · [Lab setup](../../START.md)

[← 49](../../Lectures/49-spark-execution-and-tuning/README.md) · [All sessions](../../README.md) · [51 →](../../Lectures/51-kafka-fundamentals/README.md)
