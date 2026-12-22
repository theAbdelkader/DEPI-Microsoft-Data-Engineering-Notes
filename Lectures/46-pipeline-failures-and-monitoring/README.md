# 46 · Pipeline Failures and Monitoring

Data Pipelines　/　[← 45](../../Lectures/45-airflow-intervals-and-xcom/README.md) · [All sessions](../../README.md) · [47 →](../../Lectures/47-distributed-processing/README.md)

## أعيد المحاولة قد إيه وإمتى أوقف؟

Retry مناسب لخطأ مؤقت زي انقطاع الخدمة. خطأ ثابت زي عمود أساسي ناقص محتاج تدخل. Exponential Backoff بيزوّد الانتظار بين المحاولات. حط حد للمحاولات وسجّل السبب والمدة وعدد الـRows.

## The timeout that did not mean failure

الـJob بعتت طلب لخدمة خارجية عشان تسجل دفعة. بعد 30 ثانية جالك Timeout. عندك تلات احتمالات. الطلب موصلش أصلًا، أو وصل والخدمة لسه بتشتغل، أو وصل واتنفذ والرد هو اللي ضاع. بالنسبة للكود عندك التلات حالات ممكن يطلعوا نفس الـException. لو أعدت الطلب على طول، احتمال تكون بتسجّل نفس الفلوس مرتين.

لو الخدمة بتدعم Idempotency Key، اختار رقم ثابت للعملية التجارية واستخدمه مع كل محاولة لنفس العملية. رقم محاولة التنفيذ نفسها هيتغير، وده مطلوب في الـLog، لكن لو استخدمته كمفتاح منع التكرار كل محاولة هتبان كعملية جديدة. لو مفيش دعم للمفتاح، شوف هل فيه طريقة تسأل عن حالة العملية قبل الإعادة أو تحوّل الحالات الغامضة لحد يراجعها.

### Write a recovery matrix

| Symptom | First check | Next action |
|---|---|---|
| File missing | Has the source closed the day? | Wait up to the agreed deadline |
| Required column missing | Compare schema with contract | Stop and contact the source owner |
| Commit response lost | Look up the batch key | Resume or reconcile |
| Values outside normal range | Compare with an independent source | Quarantine or approve with evidence |

رجوع الخدمة بعد العطل مش نهاية المشكلة. ممكن يبقى عندك طابور قديم لازم يخلص، وناس مستنية تقرير لسه بيتقرا من نسخة امبارح. عشان كده Alert مفيد يجاوب على أنهي فترة متأثرة، آخر مرة كانت سليمة إمتى، واللي اتنشر دلوقتي صالح لحد فين. رسالة «Task failed» لوحدها هتخلي أول ربع ساعة كلها بحث.

### Rehearse a failure

في نسخة تدريب، خزن 5 طلبات واكتب علامة نجاح منفصلة. عطّل الخطوة بعد حفظ الـ5 وقبل كتابة العلامة. شغّل من أول وجديد. اللي عايز أشوفه 5 مفاتيح مختلفة، إجمالي المدفوع 280 وعلامة نجاح واحدة للفترة. شوف الـLog كمان، لو مبينش إن فيه إعادة فأنت اختبرت صحة الناتج بس ولسه اختبار التشغيل ناقص. في الآخر اتأكد إن مهمة الإشعار مش بتخلي الـRun تظهر ناجحة لو النشر ما تمش.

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
