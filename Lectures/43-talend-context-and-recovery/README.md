# 43 · Talend Context and Recovery

Data Pipelines　/　[← 42](../../Lectures/42-talend-mapping/README.md) · [All sessions](../../README.md) · [44 →](../../Lectures/44-airflow-dags/README.md)

## نفس الـJob يشتغل على جهازين إزاي من غير تعديل كل مسار؟

Context بيحمل إعدادات متغيرة زي input_dir وbatch_id واسم الاتصال. افصل Dev عن Test. اكتب في Table وسيط أو ملف مؤقت ثم انشر بعد الفحص. اختار Commit Size بعد قياس تكلفة التراجع والكتابة.

## Restart without replaying the whole world

يوم الخميس المهمة بدأت تقرأ ملف اسمه orders.csv. يوم الجمعة الملف اتبدل في نفس المسار، وإنت لسه بتحاول تصلح فشل الخميس. لو شغلت نفس الـJob تاني ممكن تكون بتقرأ يوم مختلف تحت نفس الاسم. أول جزء في الـRecovery إنك تقدر توصل لنفس المدخلات اللي بتصلحها.

خلي فيه فرق بين business_date اللي بتحدد يوم المبيعات وrun_id اللي بيميز محاولة التنفيذ وsource_revision اللي بيميز نسخة المصدر. المحاولة التانية لنفس اليوم ليها run_id جديد، لكن نفس اليوم ونفس الـRevision لو مفيش تصحيح من المصدر. مش كل محاولة محتاجة تنتج نسخة جديدة للمستخدم.

| Context setting | Training value | Why keep it separate |
|---|---|---|
| input_dir | raw/orders | Location varies by environment |
| business_date | 2026-01-01 | Period being rebuilt |
| source_revision | 3 | Identifies corrected input |
| run_id | run_018 | Identifies this attempt |
| reject_dir | audit/rejected | Keeps invalid rows out of reports |

### Pick a failure point

في الـJob خلّي مرحلة القراءة والتنضيف تكتب نتيجة مؤقتة وربط نجاحها بالمرحلة اللي هتفحص الأعداد. لو فحص الجودة رسب، لازم المسار اللي بينشر البيانات ميشتغلش حتى لو القراءة نفسها خلصت بنجاح. الـTrigger اللي بيقول إن الـComponent خلصت مبيراجعش لوحده تعريفك للداتا المقبولة.

لو النشر بيكتب كل 100 صف في Transaction منفصلة، failure بعد 250 ممكن يكون سيب 200 في الهدف. لو بتعمل Append أعمى، تشغيل جديد كامل هيعرض نفس أول 200 مرتين. لو بتعمل Merge على مفتاح مستقر، تقدر تعيد نفس الدفعة مع اختبار إن الناتج النهائي مطابق. خد بالك إن Commit Size مش ضمان لو الـConnection مضبوطة بطريقة مختلفة. جرّب إيقاف تجريبي على هدف منفصل واقرأ اللي اتثبت فعلاً.

### A correction is a different problem

افترض إن Revision جديدة شالت طلب من ملف الخميس بالكامل. الـUpsert هيضيف ويعدل بس، فممكن الطلب القديم يفضل موجود. لو الملف Snapshot كاملة ليوم واحد ينفع تعيد بناء نطاق اليوم وتستبدله بأمان بعد الفحص. لو الملف Changes بس، غياب الطلب معناه إنه متغيرش غالبًا. محتاج Delete Event صريح قبل ما تعتبره اتحذف. عشان كده اسم الملف لوحده مش كفاية لتحديد استراتيجية التحميل.

## Recover after partial writes

في Dev ممكن المسار يبقى على جهازك، وفي Test ييجي من فولدر مشترك. عرّف input_dir وoutput_dir وbatch_id كـContext Variables ومرّر القيم وقت التشغيل. فرّق بين Context للبيئة وBatch ID للدفعة اللي هتعيدها لو حصل فشل.

افترض إن الـJob بينفذ Commit كل 100. بعد صف 250 حصل Error. لو آخر 50 لسه في Transaction واتعملها Rollback يبقى عندك 200 ثابتين. اتأكد من الـDestination نفسها، لأن عداد الـRows اللي عدت من Component ممكن يقول 250.

أسلوب بسيط إن كل إعادة تبني منطقة منفصلة لنفس النطاق. راجع العد والمبالغ، وبعد النجاح بس بدّل النسخة اللي التقرير بيقرأها. لو بتعمل Merge اختبر نفس الدفعة مرتين، وراجع إن أي E-mail أو ملف تاني متكررش مع الإعادة.

### Worked example

لو كل 100 صف بيتعملهم Commit والمهمة وقفت عند صف 250، ممكن يكون أول 200 اتثبتوا. الإعادة العمياء بـAppend هتكررهم. استخدم مفتاح دفعة وسجل حالة.

### Try it yourself

خطط لإعادة دفعة 300 صف بعد تثبيت أول 200.

<details>
<summary>Show walkthrough</summary>

أعد تجهيز النطاق لنفس batch_id ثم ادمج بمفتاح الصف. تأكد من 300 مفتاح مختلف ومطابقة القيم، وسجّل النجاح بعد النشر.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 11](../../Quizzes/11.md) · [Module assignment · 07](../../Assignments/07.md)

[← 42](../../Lectures/42-talend-mapping/README.md) · [All sessions](../../README.md) · [44 →](../../Lectures/44-airflow-dags/README.md)
