# 38 · ETL and ELT

Data Pipelines　/　[← 37](../../Lectures/37-python-data-jobs/README.md) · [All sessions](../../README.md) · [39 →](../../Lectures/39-incremental-loads-and-cdc/README.md)

## أنظف الملف قبل التحميل ولا بعده؟

Extract سحب، Transform تحويل، Load تحميل. في ETL بنحوّل قبل الوجهة التحليلية، وفي ELT بنحمل وبنستغل محرك الوجهة للتحويل. Staging مساحة مؤقتة لو محتاج أفصل الاستلام عن النشر. Push المصدر يبعت وPull المستهلك يطلب.

## Choose a transformation boundary

خلّي عندك ملف مكالمات فيه caller وtower_id وduration_ms وevent_time. المطلوب متوسط مدة المكالمة لكل برج. قبل ما أختار أداة، أحدد مين له حق يشوف caller وهل أصلًا محتاج أنقله. لو مش محتاجه أختار الـColumns المطلوبة عند الاستخراج.

احفظ مجموع المدد بالـms والعدد لكل برج. لو 3 مكالمات 500 و500 و2000، الإجمالي 3000 والمتوسط ثانية. لو حوّلت لثواني صحيحة لكل مكالمة قبل الجمع، أول اتنين هيبقوا صفر وهتطلع متوسط أقل من الحقيقي.

لما أفصل منطقة الاستلام عن النشر أقدر أفحص الدفعة قبل ما التقرير يقراها. لو التخزين الخام ممنوع لحقول معينة، افصلها عند المصدر. ولو الـWarehouse يقدر يعمل الـTransformations على Data مسموحة، تحميلها الأول يسهل إعادة الحساب من غير سحب جديد.

### Worked example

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

### Try it yourself

صمّم تحميل Data مكالمات لتقرير مدة يومي من غير ظهور الأرقام.

<details>
<summary>Show walkthrough</summary>

اقرأ الوقت والمدة ومعرف منطقة فقط، راجع الوحدة والسالب، وحمّل مجاميع بالدقائق لكل يوم ومنطقة. قارن مجموع الثواني قبل وبعد التحويل.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 09](../../Quizzes/09.md) · [Module assignment · 07](../../Assignments/07.md)

[← 37](../../Lectures/37-python-data-jobs/README.md) · [All sessions](../../README.md) · [39 →](../../Lectures/39-incremental-loads-and-cdc/README.md)
