# 56 · Azure Data Factory

Microsoft Azure · Theory　/　[← 55](../../Lectures/55-azure-storage-and-adls/README.md) · [All sessions](../../README.md) · [57 →](../../Lectures/57-synapse-analytics/README.md)

## إيه الفرق بين تعريف اتصال بDatabase وتعريف Table منها؟

Linked Service بيوصف الاتصال. Dataset بيوصف الـData أو المسار. Activity خطوة زي Copy. Pipeline بتنظم الخطوات وTrigger بيبدأ التشغيل. Integration Runtime بيقدم بيئة التنفيذ أو الاتصال المطلوبة للنقل.

## Follow one copy activity

عندي SQL داخلي وTable orders وعايز كل ليلة ملف في الـLake. في الرسم بكتب Linked Service للمصدر وواحد للوجهة، وبعدها Dataset تحدد الـTable وDataset فيها مسار ملف بتاريخ. الـPipeline بتجمع الخطوات وتستقبل run_date.

قبل Copy هراجع الـWatermark. بعد النقل أسجل عدد الـRows المنقولة وأقارنها بمصدر اتقاس بنفس الفلتر ونفس الحد الأعلى. لو العملاء نجحوا والطلبات فشلت، مينفعش أنشر علامة إن اليوم كله اكتمل. سجل حالة كل Table بشكل مستقل.

في ForEach لو كل الـTables بتكتب result.csv في نفس المكان، التوازي هيخلي النتيجة غير مضمونة. استخدم مسار فيه الـTable والتاريخ ورقم المحاولة، وبعد الفحص انشر Manifest بالمخرجات المعتمدة. ده تصميم على الورق من غير حساب Azure.

### Worked example

مصدر داخلي مش متاح مباشرة للسحابة ممكن يحتاج Self-hosted IR عنده وصول للمصدر. استخدم Parameter للتاريخ عشان نفس التعريف يخدم أيام مختلفة. Mapping Data Flow للتحويلات وCopy لنقل الـData مع إمكانيات mapping.

```mermaid
flowchart TD
    A[Trigger] --> B[Pipeline]
    B --> C[Copy activity]
    D[Source dataset] --> C
    C --> E[Lake dataset]
    E --> F[Quality check]
```

### Try it yourself

ارسم Pipeline نظرية لنسخ 3 جداول من شبكة داخلية كل ليلة مع تحقق.

<details>
<summary>Show walkthrough</summary>

قائمة جداول ثم ForEach وبعدها Copy لمسار بتاريخ ثم تحقق عدد كل Table. انشر مؤشر الاكتمال بعد نجاح التلاتة فقط.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 14](../../Quizzes/14.md) · [Module assignment · 09](../../Assignments/09.md)

[← 55](../../Lectures/55-azure-storage-and-adls/README.md) · [All sessions](../../README.md) · [57 →](../../Lectures/57-synapse-analytics/README.md)
