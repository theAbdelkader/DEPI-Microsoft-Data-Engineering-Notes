# 56 · Azure Data Factory

Microsoft Azure · Theory　/　[← 55](../../Lectures/55-azure-storage-and-adls/README.md) · [All sessions](../../README.md) · [57 →](../../Lectures/57-synapse-analytics/README.md)

## إيه الفرق بين تعريف اتصال بDatabase وتعريف Table منها؟

Linked Service بيوصف الاتصال. Dataset بيوصف الـData أو المسار. Activity خطوة زي Copy. Pipeline بتنظم الخطوات وTrigger بيبدأ التشغيل. Integration Runtime بيقدم بيئة التنفيذ أو الاتصال المطلوبة للنقل.

## Read an ADF design as a set of questions

خلينا نتصور إن فيه 3 Tables على Server الشركة. orders بتتحدث باستمرار، customers بيتسجل عليها تغييرات، وcities مرجع صغير ممكن نقرأه كله. عايزين ننقلهم للـLake كل ليلة. بدل ما نعمل 3 Pipelines متطابقة، نكتب إعدادات كل مصدر في قائمة ونتفق على خطوات مشتركة، مع الاحتفاظ بالاختلافات اللي فعلًا بتأثر على التحميل.

| Source | Mode | Incremental field | Key |
|---|---|---|---|
| orders | incremental | updated_at | order_id |
| customers | incremental | modified_at | customer_id |
| cities | full | — | city_id |

أول حاجة أسأل «هو فين؟». الـLinked Service بتوصف الاتصال بالمصدر. «هقرأ إيه؟» الـDataset بتحدد الـTable أو الملف. «مين يقدر يوصل للشبكة؟» ده دور اختيار Integration Runtime مناسب. «هعمل إيه بالبيانات؟» هنا أختار Activity. لو المطلوب نقل مع Mapping بسيط ممكن أبدأ بـCopy. لو فيه Joins وتحويلات كتير، راجع هل الأفضل Data Flow ولا SQL في الوجهة.

### One iteration inside ForEach

لما أبدأ بـorders أقرأ آخر نقطة معتمدة للـorders بالذات، وأثبت نهاية النطاق. أبني مسار فيه اسم الـTable وتاريخ الدفعة، أشغّل النقل، وأقارن النتيجة بعدد متوقع من نفس النطاق. لو فشل، أسجل سبب يمكن إعادة التشغيل بناء عليه. بعدين نفس الشغل للعملاء بس الحقل اللي عليه التحديث مختلف. المدن هتمشي في الفرع اللي بياخد نسخة كاملة.

ليه متستخدمش Watermark واحدة للتلاتة؟ افترض إن orders خلصت لحد منتصف الليل وcustomers وقفت الساعة 11. لو حفظت منتصف الليل لكل المصادر، هتضيع ساعة تغييرات عملاء. ولو نشرت مبيعات المدن قبل ما مرجع العملاء يكتمل، هتحصل مشكلة إن طلبات جديدة مش هتلاقي مدينتها.

### Make the review concrete

لو إنت اللي بتراجع التصميم اسأل فين هتلاقي رقم التشغيل لعملية Copy فشلت؟ لو أعدت cities لوحدها هل هيتم نقل orders تاني؟ لو يوم معين صفر طلبات، إيه الدليل إن النتيجة صحيحة؟ وحالة «كل الـActivities خلصت» بتتترجم إزاي لعلامة إن اليوم جاهز للتقارير؟ الإجابة على الورق مهمة قبل أي حساب سحابي لأنها بتكشف القرارات اللي أداة السحب مش هتاخدها بدالك.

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
