# 38 · ETL and ELT

Data Pipelines　/　[← 37](../../Lectures/37-python-data-jobs/README.md) · [All sessions](../../README.md) · [39 →](../../Lectures/39-incremental-loads-and-cdc/README.md)

## أنظف الملف قبل التحميل ولا بعده؟

Extract سحب، Transform تحويل، Load تحميل. في ETL بنحوّل قبل الوجهة التحليلية، وفي ELT بنحمل وبنستغل محرك الوجهة للتحويل. Staging مساحة مؤقتة لو محتاج أفصل الاستلام عن النشر. Push المصدر يبعت وPull المستهلك يطلب.

### مثال

لو مستودع التقارير ممنوع يستقبل أرقام التليفون، أشيلها قبل التحميل. لو محتاج أعيد حساب مؤشرات كتير من الخام المسموح بيه، ELT مع منطقة مقيدة اختيار وارد.

```mermaid
flowchart TD
    A[Source] --> B[Transform]
    B --> C[Load clean data]
    A --> D[Load raw data]
    D --> E[Transform in warehouse]
    C --> F[Serve]
    E --> F
```

### جرّب بنفسك

صمّم تحميل بيانات مكالمات لتقرير مدة يومي من غير ظهور الأرقام.

[Quiz 38](../../Quizzes/38.md) · [Assignment 38](../../Assignments/38.md) · [Lab setup](../../START.md)

[← 37](../../Lectures/37-python-data-jobs/README.md) · [All sessions](../../README.md) · [39 →](../../Lectures/39-incremental-loads-and-cdc/README.md)
