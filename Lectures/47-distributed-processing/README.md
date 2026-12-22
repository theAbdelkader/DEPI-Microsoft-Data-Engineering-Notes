# 47 · Distributed Processing

Big Data Processing　/　[← 46](../../Lectures/46-pipeline-failures-and-monitoring/README.md) · [All sessions](../../README.md) · [48 →](../../Lectures/48-spark-architecture/README.md)

## إمتى أضيف جهاز تاني وإمتى أكبر الجهاز الحالي؟

Volume وVelocity وVariety وVeracity وValue زوايا تقييم حجم وسرعة وتنوع وثقة وقيمة الداتا. Vertical Scaling تكبير جهاز، Horizontal إضافة أجهزة. التوازي ممكن جوه جهاز واحد والتوزيع بيضيف اتصال بين الأجهزة.

### مثال

لو شغل 100 ثانية منه 20 تسلسلي و80 قابل للتقسيم على 4، أفضل زمن نظري 40 ثانية قبل مصاريف النقل. قرب المعالجة من البيانات يقلل حركة الشبكة لو التخزين محلي.

### جرّب بنفسك

احسب زمن 120 ثانية منها 30 ثابتة والباقي على 3 عمال مع 8 ثواني نقل.

[Quiz 47](../../Quizzes/47.md) · [Assignment 47](../../Assignments/47.md) · [Lab setup](../../START.md)

[← 46](../../Lectures/46-pipeline-failures-and-monitoring/README.md) · [All sessions](../../README.md) · [48 →](../../Lectures/48-spark-architecture/README.md)
