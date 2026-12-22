# 43 · Talend Context and Recovery

Data Pipelines　/　[← 42](../../Lectures/42-talend-mapping/README.md) · [All sessions](../../README.md) · [44 →](../../Lectures/44-airflow-dags/README.md)

## نفس الـJob يشتغل على جهازين إزاي من غير تعديل كل مسار؟

Context بيحمل إعدادات متغيرة زي input_dir وbatch_id واسم الاتصال. افصل Dev عن Test. اكتب في Table وسيط أو ملف مؤقت ثم انشر بعد الفحص. اختار Commit Size بعد قياس تكلفة التراجع والكتابة.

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
