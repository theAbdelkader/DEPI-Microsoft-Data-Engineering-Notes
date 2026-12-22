# 46 · Pipeline Failures and Monitoring

Data Pipelines　/　[← 45](../../Lectures/45-airflow-intervals-and-xcom/README.md) · [All sessions](../../README.md) · [47 →](../../Lectures/47-distributed-processing/README.md)

## أعيد المحاولة قد إيه وإمتى أوقف؟

Retry مناسب لخطأ مؤقت زي انقطاع الخدمة. خطأ ثابت زي عمود أساسي ناقص محتاج تدخل. Exponential Backoff بيزوّد الانتظار بين المحاولات. حط حد للمحاولات وسجّل السبب والمدة وعدد الـRows.

## Retry with a budget

آخر ميعاد للتقرير 09:00 وبداية السحب 08:40. كل محاولة ليها Timeout 3 دقايق. لو عندي 3 محاولات وبينهم انتظار دقيقة ثم دقيقتين، أسوأ زمن للسحب 12 دقيقة. فاضل 8 للتحويل والنشر قبل أي وقت انتظار إضافي.

لو التحويل بياخد 10 دقايق يبقى زيادة الـRetries ممكن تخلي الـJob تنجح بس تتأخر. خلي الـAlert يوضح وقت أول فشل وسبب آخر فشل والفترة المتأثرة. ميزة Backoff إننا منضغطش على خدمة لسه بتتعافى. Jitter بيوزع إعادة المحاولة بين العملاء.

فرّق بين Retry لنفس الفترة وBackfill لمجموعة فترات قديمة. بعد العطل ابدأ بأصغر نطاق يثبت الإصلاح. راجع آثار خارجية زي إرسال تنبيه مرتين، وسجل مين اتأثر وآخر نسخة سليمة اتنشرت إمتى.

### Worked example

لو الكتابة نجحت وحفظ الـWatermark فشل، المحاولة الجاية هتشوف نفس الـData. خلّي الدمج قابل للتكرار وثبّت نقطة التقدم بعد التأكد. لو الاتنين في نفس الـDatabase ممكن معاملة واحدة تضمهم.

### Follow the code

[trace.py](trace.py)

```python
timeouts = [3,3,3]
waits = [1,2]
elapsed = 0
for i, duration in enumerate(timeouts):
    elapsed += duration
    print('attempt',i+1,'ends at',elapsed)
    if i<len(waits):
        elapsed += waits[i]
print('minutes left',20-elapsed)
```

#### Output

```text
attempt 1 ends at 3
attempt 2 ends at 7
attempt 3 ends at 12
minutes left 8
```

جرّب زوّد محاولة 3 دقايق وانتظار 4 قبلها وشوف كام دقيقة فاضلة.

### Try it yourself

صمّم تجربة فشل بعد الكتابة وقبل تحديث نقطة التقدم.

<details>
<summary>Show walkthrough</summary>

أوقف التشغيل بعد الكتابة، تأكد إن النقطة القديمة محفوظة. أعد نفس الدفعة. المتوقع 5 مفاتيح و280 مدفوع ونقطة واحدة جديدة بعد النجاح.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 11](../../Quizzes/11.md) · [Module assignment · 07](../../Assignments/07.md)

[← 45](../../Lectures/45-airflow-intervals-and-xcom/README.md) · [All sessions](../../README.md) · [47 →](../../Lectures/47-distributed-processing/README.md)
