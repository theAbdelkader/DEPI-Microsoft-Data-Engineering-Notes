# 49 · Spark Execution and Tuning

Big Data Processing　/　[← 48](../../Lectures/48-spark-architecture/README.md) · [All sessions](../../README.md) · [50 →](../../Lectures/50-file-formats-and-lake-tables/README.md)

## ليه filter بيخلص بسرعة وأول show بياخد وقت؟

Transformations بتبني الخطة بشكل Lazy. Action زي show بيطلب ناتج. Narrow تحويل محلي زي فلتر، وWide زي تجميع بمفتاح غالبًا محتاج Shuffle لنقل البيانات. الـShuffle ممكن يفصل Stages.

### مثال

لو 90% من السجلات لمدينة واحدة، جزء واحد ممكن يتأخر بسبب Skew. Broadcast Join ممكن ينقل مرجع صغير لكل Executor بدل تحريك الجدول الكبير. cache ينفع مع إعادة الاستخدام وpersist يسمح بمستويات تخزين مختلفة.

المثال الوحيد الاختياري محتاج بيئة PySpark مع Java متوافقة. شغّل `python optional.py` من فولدر المحاضرة. القراءة النظرية كافية لباقي المسار.

### ملفات التطبيق

[optional.py](optional.py)

### جرّب بنفسك

رتّب اختيار الأعمدة وفلترة paid والتجميع والعرض. إيه المتوقع في المثال الاختياري؟

[Quiz 49](../../Quizzes/49.md) · [Assignment 49](../../Assignments/49.md) · [Lab setup](../../START.md)

[← 48](../../Lectures/48-spark-architecture/README.md) · [All sessions](../../README.md) · [50 →](../../Lectures/50-file-formats-and-lake-tables/README.md)
