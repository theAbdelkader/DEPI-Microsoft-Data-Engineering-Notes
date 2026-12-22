# 44 · Airflow DAGs

Data Pipelines　/　[← 43](../../Lectures/43-talend-context-and-recovery/README.md) · [All sessions](../../README.md) · [45 →](../../Lectures/45-airflow-intervals-and-xcom/README.md)

## إيه الفرق بين إن المهمة تشتغل الساعة 2 وإنها تستنى المصدر؟

Scheduling بيحدد الميعاد وOrchestration بينظم الاعتماديات. الـDAG رسم موجه مفيهوش دورات. Task وحدة تنفيذ وOperator وصف شغلها. Scheduler بيحدد الجاهز وExecutor بينظم التنفيذ والـWorkers بتشغّل المهام حسب الإعداد.

### مثال

اسحب العملاء والطلبات بالتوازي. مينفعش تنشر تقرير المدن إلا لما الاتنين يخلصوا ويتراجعوا. Sensor مناسب لانتظار إشارة جاهزية بحد زمني. خلي شغل السحب داخل المهمة.

```mermaid
flowchart TD
    A[Orders] --> B[Validate orders]
    C[Customers] --> D[Validate customers]
    B --> E[Merge]
    D --> E
    E --> F[Reconcile]
    F --> G[Publish]
```

ملف الـDAG مثال اختياري لبيئة Airflow 2.x مجهزة. حطه في مجلد dags التجريبي وابدأ orders_training يدويًا. المصدرين مصغرين داخل الكود لتوضيح الاعتماديات من غير خدمات خارجية. النتيجة Cairo=200 وGiza=80 في سجل publish. في الشغل الفعلي مرّر مسارات للبيانات الكبيرة.

### ملفات التطبيق

[dag_example.py](dag_example.py)

### جرّب بنفسك

ارسم DAG فيه مصدرين والتحقق من كل واحد ثم دمج ونشر. فين التوازي؟

[Quiz 44](../../Quizzes/44.md) · [Assignment 44](../../Assignments/44.md) · [Lab setup](../../START.md)

[← 43](../../Lectures/43-talend-context-and-recovery/README.md) · [All sessions](../../README.md) · [45 →](../../Lectures/45-airflow-intervals-and-xcom/README.md)
