# 03 · Data Engineering Lifecycle

Data Engineering Fundamentals　/　[← 02](../../Lectures/02-few-shot-and-evaluation/README.md) · [All sessions](../../README.md) · [04 →](../../Lectures/04-data-sources-and-contracts/README.md)

## العميل دفع دلوقتي، إمتى الفلوس تظهر في التقرير؟

الـData Engineer مسؤول عن رحلة البيانات من المصدر للاستخدام. الـIngestion بينقلها، الـStorage بيحفظها، الـTransformation بيوحّد معناها والـServing بيجهزها للاستعلام. الـAnalyst يفسر الأرقام والـData Scientist ممكن يستخدمها للتنبؤ.

### مثال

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

### جرّب بنفسك

ارسم رحلة بيانات استهلاك شبكة من برج لتقرير بالساعة وحدد نقطة فحص.

[Quiz 03](../../Quizzes/03.md) · [Assignment 03](../../Assignments/03.md) · [Lab setup](../../START.md)

[← 02](../../Lectures/02-few-shot-and-evaluation/README.md) · [All sessions](../../README.md) · [04 →](../../Lectures/04-data-sources-and-contracts/README.md)
