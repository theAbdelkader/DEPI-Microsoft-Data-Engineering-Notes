# 58 · Azure Processing Choices

Microsoft Azure · Theory　/　[← 57](../../Lectures/57-synapse-analytics/README.md) · [All sessions](../../README.md) · [59 →](../../Lectures/59-identity-governance-and-cost/README.md)

## أختار إيه لتدفق قياسات وأرشيف شهري في نفس التصميم؟

Event Hubs لاستقبال تيار أحداث، وStream Analytics لمعالجة مستمرة زي التجميع الزمني. Azure Databricks وSynapse Spark بيئات لحسابات Spark. ADF لتنظيم خطوات النقل. كل مكوّن لازم يحل احتياج واضح.

### مثال

إنذار حمل عالي ممكن يطلع من نافذة 5 دقايق على التيار، بينما الخام يروح للتخزين وإعادة الحساب التاريخي. Fabric وOneLake مصطلحات إضافية للمقارنة بين منصة موحدة وتصميم من خدمات منفصلة.

```mermaid
flowchart TD
    A[Event Hubs] --> B[Stream Analytics]
    B --> C[Alert]
    A --> D[Raw archive]
    D --> E[Daily aggregation]
    E --> F[Reconciled report]
```

### جرّب بنفسك

صمّم مسارين لعدادات شبكة مع تصحيح متأخر واحتفظ بمصدر تدقيق.

[Quiz 58](../../Quizzes/58.md) · [Assignment 58](../../Assignments/58.md) · [Lab setup](../../START.md)

[← 57](../../Lectures/57-synapse-analytics/README.md) · [All sessions](../../README.md) · [59 →](../../Lectures/59-identity-governance-and-cost/README.md)
