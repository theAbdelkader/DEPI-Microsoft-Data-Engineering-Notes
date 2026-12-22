# 06 · Batch and Streaming

Data Engineering Fundamentals　/　[← 05](../../Lectures/05-operational-and-analytical-storage/README.md) · [All sessions](../../README.md) · [07 →](../../Lectures/07-quality-governance-and-reliability/README.md)

## التقرير محتاج يتحدث كل ثانية فعلًا؟

Batch بيعالج مجموعة محدودة كل فترة. Stream بيتعامل مع أحداث مستمرة. Latency هي مدة انتظار الحدث وThroughput عدد الأحداث في وحدة الزمن. Lambda بتفصل مسار تاريخي عن السريع، وKappa بتعتمد على مسار أحداث قابل لإعادة التشغيل.

### مثال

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

### جرّب بنفسك

اختار طريقة لتقرير شهري وتنبيه انقطاع برج خلال 30 ثانية مع سبب.

[Quiz 06](../../Quizzes/06.md) · [Assignment 06](../../Assignments/06.md) · [Lab setup](../../START.md)

[← 05](../../Lectures/05-operational-and-analytical-storage/README.md) · [All sessions](../../README.md) · [07 →](../../Lectures/07-quality-governance-and-reliability/README.md)
