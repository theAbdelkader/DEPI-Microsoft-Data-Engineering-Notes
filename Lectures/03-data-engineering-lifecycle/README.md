# 03 · Data Engineering Lifecycle

Data Engineering Fundamentals　/　[← 02](../../Lectures/02-few-shot-and-evaluation/README.md) · [All sessions](../../README.md) · [04 →](../../Lectures/04-data-sources-and-contracts/README.md)

## العميل دفع دلوقتي، إمتى الفلوس تظهر في التقرير؟

الـData Engineer مسؤول عن رحلة الـData من المصدر للاستخدام. الـIngestion بينقلها، الـStorage بيحفظها، الـTransformation بيوحّد معناها والـServing بيجهزها للQuery. الـAnalyst يفسر الأرقام والـData Scientist ممكن يستخدمها للتنبؤ.

## Trace a late reading

خلّينا نمشي مع قراءة واحدة من برج موبايل. البرج قاس الـTraffic الساعة 09:58. الملف اتقفل 10:00، وصل 10:06، الـJob اشتغل 10:15 وخلص 10:17، والـReport عمل Refresh 10:30. وقتها المستخدم شاف القراءة لأول مرة.

لو فتحت الـLogs هتلاقي الـJob أخد دقيقتين. من ناحية المستخدم القراءة أخدت 32 دقيقة. وزعهم على المراحل. دقيقتين قبل قفل الملف، 6 نقل، 9 انتظار، 2 Processing و13 انتظار للعرض. لو وفرت نص وقت الـProcessing ممكن تفضل مستني نفس ميعاد الـRefresh.

عشان أعرف أراجع الكلام ده بعد أسبوع، بسجّل مع كل Batch وقت الحدث ووقت الاستلام وبداية التشغيل ونهاية النشر وBatch ID. ومحتاج أرجع من رقم ظاهر في التقرير للملفات اللي ساهمت فيه. هنا بتبان فايدة الـLineage.

### Worked example

طلب اتدفع 10:00 واتسحب 10:05 واتنشر 10:12. زمن الوصول للتقرير 12 دقيقة، منهم 7 بعد السحب. تسجيل timestamps لكل مرحلة بيحدد مكان التأخير.

```mermaid
flowchart TD
    A[Source] --> B[Ingest]
    B --> C[Raw store]
    C --> D[Clean]
    D --> E[Quality gate]
    E -->|Pass| F[Report]
    E -->|Fail| G[Quarantine]
```

### Try it yourself

ارسم رحلة Data استهلاك شبكة من برج لتقرير بالساعة وحدد نقطة فحص.

<details>
<summary>Show walkthrough</summary>

عداد البرج ← ملف قراءات ← تخزين خام ← إزالة التكرار بمفتاح البرج والوقت ← مجموع لكل ساعة. قارن عدد الأبراج المستلمة بقائمة الأبراج النشطة.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 01](../../Quizzes/01.md) · [Module assignment · 01](../../Assignments/01.md)

[← 02](../../Lectures/02-few-shot-and-evaluation/README.md) · [All sessions](../../README.md) · [04 →](../../Lectures/04-data-sources-and-contracts/README.md)
