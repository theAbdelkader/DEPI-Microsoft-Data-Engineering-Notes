# 43 · Talend Context and Recovery

Data Pipelines　/　[← 42](../../Lectures/42-talend-mapping/README.md) · [All sessions](../../README.md) · [44 →](../../Lectures/44-airflow-dags/README.md)

## نفس الـJob يشتغل على جهازين إزاي من غير تعديل كل مسار؟

Context بيحمل إعدادات متغيرة زي input_dir وbatch_id واسم الاتصال. افصل Dev عن Test. اكتب في جدول وسيط أو ملف مؤقت ثم انشر بعد الفحص. اختار Commit Size بعد قياس تكلفة التراجع والكتابة.

### مثال

لو كل 100 صف بيتعملهم Commit والمهمة وقفت عند صف 250، ممكن يكون أول 200 اتثبتوا. الإعادة العمياء بـAppend هتكررهم. استخدم مفتاح دفعة وسجل حالة.

### جرّب بنفسك

خطط لإعادة دفعة 300 صف بعد تثبيت أول 200.

[Quiz 43](../../Quizzes/43.md) · [Assignment 43](../../Assignments/43.md) · [Lab setup](../../START.md)

[← 42](../../Lectures/42-talend-mapping/README.md) · [All sessions](../../README.md) · [44 →](../../Lectures/44-airflow-dags/README.md)
