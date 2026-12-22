# 41 · Talend Jobs

Data Pipelines　/　[← 40](../../Lectures/40-validation-and-reconciliation/README.md) · [All sessions](../../README.md) · [42 →](../../Lectures/42-talend-mapping/README.md)

## لما أفتح Talend أبدأ بالمكوّن ولا بشكل الصف؟

الـJob رسم تدفق. الـComponent خطوة، والـSchema أسماء الحقول وأنواعها. Metadata بتسمح بإعادة استعمال تعريف الملف والاتصال. Row Main بينقل صفوف وOnSubjobOk بيبدأ شغل تالي بعد نجاح الجزء السابق.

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
