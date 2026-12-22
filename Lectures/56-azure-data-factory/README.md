# 56 · Azure Data Factory

Microsoft Azure · Theory　/　[← 55](../../Lectures/55-azure-storage-and-adls/README.md) · [All sessions](../../README.md) · [57 →](../../Lectures/57-synapse-analytics/README.md)

## إيه الفرق بين تعريف اتصال بقاعدة بيانات وتعريف جدول منها؟

Linked Service بيوصف الاتصال. Dataset بيوصف البيانات أو المسار. Activity خطوة زي Copy. Pipeline بتنظم الخطوات وTrigger بيبدأ التشغيل. Integration Runtime بيقدم بيئة التنفيذ أو الاتصال المطلوبة للنقل.

### مثال

مصدر داخلي مش متاح مباشرة للسحابة ممكن يحتاج Self-hosted IR عنده وصول للمصدر. استخدم Parameter للتاريخ عشان نفس التعريف يخدم أيام مختلفة. Mapping Data Flow للتحويلات وCopy لنقل البيانات مع إمكانيات mapping.

```mermaid
flowchart TD
    A[Trigger] --> B[Pipeline]
    B --> C[Copy activity]
    D[Source dataset] --> C
    C --> E[Lake dataset]
    E --> F[Quality check]
```

### جرّب بنفسك

ارسم Pipeline نظرية لنسخ 3 جداول من شبكة داخلية كل ليلة مع تحقق.

[Quiz 56](../../Quizzes/56.md) · [Assignment 56](../../Assignments/56.md) · [Lab setup](../../START.md)

[← 55](../../Lectures/55-azure-storage-and-adls/README.md) · [All sessions](../../README.md) · [57 →](../../Lectures/57-synapse-analytics/README.md)
