# 06 · Batch and Streaming

Data Engineering Fundamentals　/　[← 05](../../Lectures/05-operational-and-analytical-storage/README.md) · [All sessions](../../README.md) · [07 →](../../Lectures/07-quality-governance-and-reliability/README.md)

## التقرير محتاج يتحدث كل ثانية فعلًا؟

Batch بيعالج مجموعة محدودة كل فترة. Stream بيتعامل مع أحداث مستمرة. Latency هي مدة انتظار الحدث وThroughput عدد الأحداث في وحدة الزمن. Lambda بتفصل مسار تاريخي عن السريع، وKappa بتعتمد على مسار أحداث قابل لإعادة التشغيل.

## Latency budget

لو عندي Batch بيبدأ كل 15 دقيقة وبيستغرق 4 دقايق وبيقرأ اللي موجود عند البداية، حدث وصل 10:01 مش هيدخل تشغيل 10:00. هيدخل 10:15 ويبان 10:19. ده 18 دقيقة انتظار رغم إن الـJob بياخد 4 بس.

مع وصول منتظم، متوسط انتظار البداية حوالي 7.5 دقيقة، ونضيف 4 يبقى 11.5. أسوأ حالة قريبة من 19 دقيقة لو مفيش Queue. لو المطلوب كل Event يظهر خلال 10 دقايق يبقى حتى المتوسط مش مناسب. تقصير الـInterval ممكن يساعد بشرط إن الشغل يلحق يخلص.

في الـStreaming أنا برضه بدفع تكلفة تجميع ونقل وحفظ حالة. لو مستخدم التقرير بيتفرج مرة في اليوم، غالبًا الأهم إني أعرف أعيد بناء يوم كامل لو المصدر صحح خطأ. اختبر اختيارك على حدث متأخر وعلى يوم تشغيل وقع بالكامل.

### Worked example

في Medallion بنسمي الخام Bronze، والمنظف Silver، والمجمع للاستخدام Gold. التقسيم ده ينفع مع Batch أو Stream. أقدر أعيد حساب Gold لو تعريف الإيراد اتغير طالما التفاصيل موجودة.

```mermaid
flowchart TD
    A[Events] --> B[Stream]
    A --> C[Archive]
    C --> D[Batch correction]
    B --> E[Initial estimate]
    D --> F[Daily result]
    E --> F
```

### Try it yourself

اختار طريقة لتقرير شهري وتنبيه انقطاع برج خلال 30 ثانية مع سبب.

<details>
<summary>Show walkthrough</summary>

تقرير Batch بعد إغلاق الشهر. للتنبيه استخدم أحداث متدفقة مع heartbeat ومؤقت لاكتشاف الغياب. حدد ميزانية وقت لكل مرحلة تحت 30 ثانية.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 02](../../Quizzes/02.md) · [Module assignment · 01](../../Assignments/01.md)

[← 05](../../Lectures/05-operational-and-analytical-storage/README.md) · [All sessions](../../README.md) · [07 →](../../Lectures/07-quality-governance-and-reliability/README.md)
