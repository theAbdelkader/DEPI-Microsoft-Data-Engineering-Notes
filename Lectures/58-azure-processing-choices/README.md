# 58 · Azure Processing Choices

Microsoft Azure · Theory　/　[← 57](../../Lectures/57-synapse-analytics/README.md) · [All sessions](../../README.md) · [59 →](../../Lectures/59-identity-governance-and-cost/README.md)

## أختار إيه لتدفق قياسات وأرشيف شهري في نفس التصميم؟

Event Hubs لاستقبال تيار أحداث، وStream Analytics لمعالجة مستمرة زي التجميع الزمني. Azure Databricks وSynapse Spark بيئات لحسابات Spark. ADF لتنظيم خطوات النقل. كل مكوّن لازم يحل احتياج واضح.

## Make a latency budget

مطلوب تنبيه لو برج استهلاكه عدى حد معين ويظهر التنبيه خلال 60 ثانية من لحظة تخطي الحد. ارسم استقبال Event Hubs، تجميع Stream Analytics، وإرسال التنبيه. لو استنيت نافذة خمس دقايق تقفل عشان تطلع أول نتيجة، ممكن الشرط الزمني يتكسر حتى لو الحساب سريع.

افترض إن الاستقبال أخد 8 ثواني والتجميع 25 والإرسال 12. الإجمالي 45 ثانية، باقي 15 لأي Queue أو إعادة محاولة. راجع الحالات البطيئة مش المتوسط بس. عرّف هل الشرط على قراءة واحدة ولا متوسط متحرك لفترة كاملة.

احفظ الـRaw Events في مسار منفصل عشان تقرير آخر اليوم يقدر يعالج المتأخر ويشيل التكرار. لو التنبيه اتبعت غلط، تصحيح التقرير مش هيمسح أثره. سجّل هوية التنبيه واربطها بالقراءات اللي سبّبته.

### Worked example

إنذار حمل عالي ممكن يطلع من نافذة 5 دقايق على التيار، بينما الخام يروح للتخزين وإعادة الحساب التاريخي. Fabric وOneLake مصطلحات إضافية للمقارنة بين منصة موحدة وتصميم من خدمات منفصلة.

```mermaid
flowchart TD
    A[Event Hubs] --> B[Stream Analytics]
    B --> C[Alert]
    A --> D[Raw archive]
    D --> E[Daily aggregation]
    E --> F[Reconciled report]
```

### Try it yourself

صمّم مسارين لعدادات شبكة مع تصحيح متأخر واحتفظ بمصدر تدقيق.

<details>
<summary>Show walkthrough</summary>

Event Hubs يغذي Stream Analytics للتنبيه ومسار حفظ خام في ADLS. تجميع ليلي يعيد الحساب بمفتاح الحدث ويصدر التصحيحات منفصلة.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 14](../../Quizzes/14.md) · [Module assignment · 09](../../Assignments/09.md)

[← 57](../../Lectures/57-synapse-analytics/README.md) · [All sessions](../../README.md) · [59 →](../../Lectures/59-identity-governance-and-cost/README.md)
