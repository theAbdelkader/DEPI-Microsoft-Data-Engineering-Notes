# 45 · Airflow Intervals and XCom

Data Pipelines　/　[← 44](../../Lectures/44-airflow-dags/README.md) · [All sessions](../../README.md) · [46 →](../../Lectures/46-pipeline-failures-and-monitoring/README.md)

## لو أعدت تشغيل يوم امبارح، هقرأ ملف أنهي يوم؟

اربط مسار الملف بـData Interval بتاع التشغيل. Cron زي 0 2 * * * يعني الساعة 2 يوميًا بتوقيت الجدول. فترة الجدولة من 2 لـ2 مش بالضرورة يوم تقويمي. Backfill تشغيل فترات تاريخية وCatchup سياسة للحاق بالفترات الفائتة.

### مثال

XCom مناسب لقيم صغيرة زي path وrow_count بين المهام. خزّن الملف نفسه في مساحة مشتركة. ملف محلي على Worker ممكن ميظهرش على التاني. استخدم نطاق [start,end) عشان متكررش الحد.

### جرّب بنفسك

صمّم مسارات يومين 1 و2 يناير بتوقيت UTC وأعد اليوم الأول من غير لمس التاني.

[Quiz 45](../../Quizzes/45.md) · [Assignment 45](../../Assignments/45.md) · [Lab setup](../../START.md)

[← 44](../../Lectures/44-airflow-dags/README.md) · [All sessions](../../README.md) · [46 →](../../Lectures/46-pipeline-failures-and-monitoring/README.md)
