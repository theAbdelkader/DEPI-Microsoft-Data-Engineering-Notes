# 48 · Spark Architecture

Big Data Processing　/　[← 47](../../Lectures/47-distributed-processing/README.md) · [All sessions](../../README.md) · [49 →](../../Lectures/49-spark-execution-and-tuning/README.md)

## مين بيقرر تقسيم الشغل في Spark ومين بينفّذه؟

Driver بيبني خطة وينسّق المهام، Cluster Manager بيوفر موارد وExecutors بتشغل Tasks وتخزّن بيانات مؤقتة. Partition جزء منطقي من البيانات. في Stage واحدة غالبًا فيه Task لكل جزء للمعالجة.

### مثال

RDD مجموعة موزعة منخفضة المستوى. DataFrame جدول بـSchema يسمح بتحسين الخطة. Dataset بواجهة typed في Scala وJava. PySpark بيستخدم DataFrames. جمع كل الناتج بـcollect ممكن يضغط ذاكرة الـDriver.

```mermaid
flowchart TD
    A[Driver] --> B[Cluster manager]
    B --> C[Executor 1]
    B --> D[Executor 2]
    C --> E[Task 1]
    D --> F[Task 2]
```

### جرّب بنفسك

توقع أثر فشل Executor شايل Partition ناتجة من تحويلات قابلة للإعادة.

[Quiz 48](../../Quizzes/48.md) · [Assignment 48](../../Assignments/48.md) · [Lab setup](../../START.md)

[← 47](../../Lectures/47-distributed-processing/README.md) · [All sessions](../../README.md) · [49 →](../../Lectures/49-spark-execution-and-tuning/README.md)
