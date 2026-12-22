# 42 · Talend Mapping

Data Pipelines　/　[← 41](../../Lectures/41-talend-jobs/README.md) · [All sessions](../../README.md) · [43 →](../../Lectures/43-talend-context-and-recovery/README.md)

## أوصل بيانات المدينة للمبيعات وأحافظ على الطلب اللي ملوش تطابق إزاي؟

في tMap عندي Main flow للطلبات وLookup للعملاء. حدّد مفتاح الربط ونوعه وفكر في تعدد التطابق. tFilterRow للفلترة وtJoin لربط أبسط، وtAggregateRow للتجميع.

### مثال

اعمل Left Outer Join ثم مخرج للمدفوع المتطابق وآخر للحالات غير المطابقة. خلّي شروط المخارج متنافية لو هتجمع أعدادها. اجمع المدفوع حسب المدينة بعد التأكد من تفرّد العميل.

```mermaid
flowchart TD
    A[tFileInputDelimited] -->|Main| B[tMap]
    C[Customers] -->|Lookup| B
    B -->|Matched paid| D[tAggregateRow]
    B -->|Missing customer| E[Reject log]
    B -->|Other status| F[Audit]
```

### جرّب بنفسك

احذف العميل 2 من نسخة Lookup وحدد مخرجات المدفوع وغير المدفوع والمفقود.

[Quiz 42](../../Quizzes/42.md) · [Assignment 42](../../Assignments/42.md) · [Lab setup](../../START.md)

[← 41](../../Lectures/41-talend-jobs/README.md) · [All sessions](../../README.md) · [43 →](../../Lectures/43-talend-context-and-recovery/README.md)
