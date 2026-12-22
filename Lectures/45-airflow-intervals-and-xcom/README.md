# 45 · Airflow Intervals and XCom

Data Pipelines　/　[← 44](../../Lectures/44-airflow-dags/README.md) · [All sessions](../../README.md) · [46 →](../../Lectures/46-pipeline-failures-and-monitoring/README.md)

## لو أعدت تشغيل يوم امبارح، هقرأ ملف أنهي يوم؟

اربط مسار الملف بـData Interval بتاع التشغيل. Cron زي 0 2 * * * يعني الساعة 2 يوميًا بتوقيت الـSchedule. فترة الـScheduling من 2 لـ2 مش بالضرورة يوم تقويمي. Backfill تشغيل فترات تاريخية وCatchup سياسة للحاق بالفترات الفائتة.

## The run date trap

فيه فرق بين وقت تشغيل الـTask والفترة اللي مسؤولة عنها. Job بتاعة 1 يناير ممكن تشتغل 2 يناير بعد اكتمال اليوم أو تتعاد يوم 10. لو بكتب اسم الملف من now() ممكن أنشر 10 يناير مكان 1 يناير.

أبني الـPath من بداية الفترة مع Timezone متفق عليها. الشرط event_time من البداية شامل لحد النهاية غير شاملة. الحدث اللي حصل بالظبط 00:00 يوم 2 يدخل مرة واحدة يوم 2. لو التقرير محلي، احسب حدود اليوم المحلي وبعدين حوّلها لـUTC قبل المقارنة.

الـXCom في الـDAG الصغير شايل قيم بسيطة. في الشغل الحقيقي مرّر manifest فيه مكان الملف وعدد الـRows ورقم التشغيل. خلي المهمة اللي بعدها تتأكد إن الملف مكتمل ومتاح على مساحة مشتركة، مش مجرد path على Worker تاني.

### Worked example

XCom مناسب لقيم صغيرة زي path وrow_count بين المهام. خزّن الملف نفسه في مساحة مشتركة. ملف محلي على Worker ممكن ميظهرش على التاني. استخدم نطاق [start,end) عشان متكررش الحد.

### Follow the code

[trace.py](trace.py)

```python
from datetime import date,timedelta
start=date(2026,1,1)
for i in (0,1,0):
    day=start+timedelta(days=i)
    print('orders/day='+day.isoformat(),day,day+timedelta(days=1))
```

#### Output

```text
orders/day=2026-01-01 2026-01-01 2026-01-02
orders/day=2026-01-02 2026-01-02 2026-01-03
orders/day=2026-01-01 2026-01-01 2026-01-02
```

ده تمرين Python محلي على توليد المسار. تالت سطر إعادة لنفس الفترة، مفيش استخدام لساعة الجهاز.

### Try it yourself

صمّم مسارات يومين 1 و2 يناير بتوقيت UTC وأعد اليوم الأول من غير لمس التاني.

<details>
<summary>Show walkthrough</summary>

استخدم orders/day=2026-01-01 وorders/day=2026-01-02. ابعت المسار والعدد فقط. استبدل نطاق الأول ذريًا بعد فحصه.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 11](../../Quizzes/11.md) · [Module assignment · 07](../../Assignments/07.md)

[← 44](../../Lectures/44-airflow-dags/README.md) · [All sessions](../../README.md) · [46 →](../../Lectures/46-pipeline-failures-and-monitoring/README.md)
