# 41 · Talend Jobs

Data Pipelines　/　[← 40](../../Lectures/40-validation-and-reconciliation/README.md) · [All sessions](../../README.md) · [42 →](../../Lectures/42-talend-mapping/README.md)

## لما أفتح Talend أبدأ بالمكوّن ولا بشكل الصف؟

الـJob رسم تدفق. الـComponent خطوة، والـSchema أسماء الحقول وأنواعها. Metadata بتسمح بإعادة استعمال تعريف الملف والاتصال. Row Main بينقل صفوف وOnSubjobOk بيبدأ شغل تالي بعد نجاح الجزء السابق.

## Build the job one connection at a time

افتح Talend وتخيل إننا هنستقبل الملف بتاع الطلبات كل صباح من فرع مختلف. قبل ما أحط Database Output، عايز أشوف Talend فهم الملف إزاي. دي خطوة مهمة لأن فيه أخطاء بتحصل قبل ما تكتب أي Transformation. لو الفاصل اتقري غلط، كل اللي بعدها هيبقى شغال على شكل مختلف عن اللي متخيله.

هتلاقي في الـPalette مكوّنات تقدر تسحبها للـWorkspace. أول Job خليه باسم واضح زي read_orders. هتحتاج tFileInputDelimited وtLogRow بس. اختار مسار نسخة محلية من [orders.csv](../../data/orders.csv). اضبط الـField Separator على فاصلة، أول سطر Header، والـEncoding على UTF-8. أسماء الإعدادات ومكانها ممكن يختلفوا حسب نسخة الواجهة.

### Read the schema from left to right

| Position | Name | First pass | What to inspect |
|---:|---|---|---|
| 1 | id | String | 101 through 105 |
| 2 | customer_id | String | Values repeated across orders |
| 3 | amount | String | An empty field on 104 |
| 4 | status | String | Three possible values |
| 5 | day | String | Fixed year-month-day format |

ليه بادئ كله String مع إن السعر رقم؟ في المعاينة عايز أشوف النص زي ما وصل وأفصل مشكلة القراءة عن قرار التحويل. لو عيّنت amount نوع primitive لا يقبل قيمة ناقصة بدري، ممكن الصف يترفض قبل ما أقدر أحدد سبب غيابه. بعد ما أتأكد من القراءة، أختار النوع المالي والـNullable حسب العقد.

وصّل Row Main من القارئ للعرض وشغّل مع كام سطر صغير. شوف هل الرقم 104 ظاهر وهل الحالة pending موجودة في العمود الرابع. لو لقيت pending في العمود التالت يبقى الفراغ اللي قبلها متقراش زي ما كنت متوقع. ارجع للسطر الأصلي وشوف عدد الفواصل قبل ما تعمل أي Mapping.

### Break the file on purpose

في نسخة تجريبية أضف عمود note في الهيدر وفي آخر كل سطر. اكتب ملاحظة محاطة باقتباس جواها فاصلة زي `"delayed, call later"`. جرّب وضع القراءة البسيط وبعدها إعدادات CSV للتعامل مع text enclosure. المطلوب إن الـnote تفضل عمود واحد. لو الملف عندك بيسمح بسطر جديد جوه الملاحظة، عد أسطر النص العادي مش مقياس مضمون لعدد الـRecords.

لما الشكل يثبت، قرر هتحتفظ بالـSchema في الـJob ولا كـMetadata مشتركة. لو نفس المصدر بيستخدمه 6 Jobs تعريف مركزي يسهّل التوحيد، لكن أي تغيير فيه لازم تختبر أثره على الستة. احتفظ بعينة صغيرة فيها الحالات الصعبة عشان تستخدمها بعد كل تعديل.

## Set up the first flow

لو أول مرة تفتح Talend تخيل إن كل Component بياخد Rows ويسلّمها للي بعده. ابدأ بمصدر واحد ومخرج عرض. في tFileInputDelimited اختار orders.csv من data وراجع الـEncoding والـField Separator والـRow Separator من المعاينة.

عرّف الـColumns بالترتيب id وcustomer_id وamount وstatus وday. في أول تجربة خليهم String. وصّل Row Main لـtLogRow وخلي العرض Tableي. لو لقيت العنوان وسط الـRows اضبط Header. لو كل سطر في عمود واحد راجع الفاصل قبل ما تغيّر الـTypes.

بعد المعاينة ضيف tMap وخلي مخرج فيه الـID والحالة بعد trim. اعرض النتيجة تاني. إضافة Component واحدة في كل تجربة بتحدد بالظبط إمتى الطلب 104 اختفى. اتأكد من إعدادات التعامل مع Empty String وNull قبل ما تحوّل المبلغ لرقم.

### Worked example

في تدريب محلي استخدم tFileInputDelimited للملف مع Header=1 وفاصلة، ثم tMap لتحديد الحقول ثم tLogRow للمعاينة. اقرأ amount كنص الأول عشان تفرق بين الفراغ والنص التالف.

### Try it yourself

صمّم Job يستقبل orders.csv ويعرض الخمس صفوف بشكل صحيح.

<details>
<summary>Show walkthrough</summary>

عرّف 5 أعمدة بنفس الترتيب وحدد UTF-8 وHeader=1. راجع وجود 101 و105 والفراغ للطلب 104 في الـpreview قبل كتابة أي Table.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 10](../../Quizzes/10.md) · [Module assignment · 07](../../Assignments/07.md)

[← 40](../../Lectures/40-validation-and-reconciliation/README.md) · [All sessions](../../README.md) · [42 →](../../Lectures/42-talend-mapping/README.md)
