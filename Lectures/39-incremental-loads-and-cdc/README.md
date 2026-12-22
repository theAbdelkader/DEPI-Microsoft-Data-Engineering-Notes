# 39 · Incremental Loads and CDC

Data Pipelines　/　[← 38](../../Lectures/38-etl-and-elt/README.md) · [All sessions](../../README.md) · [40 →](../../Lectures/40-validation-and-reconciliation/README.md)

## إزاي أسحب الجديد من غير ما أفوّت صفين ليهم نفس التوقيت؟

Full Load بيقرأ النطاق كله. Incremental بيحدد التغيير بعد نقطة محفوظة High Watermark. CDC بيلتقط تغييرات زي insert وupdate وdelete. Append بيزوّد، Overwrite بيستبدل نطاق، وMerge بيوفّق حسب المفتاح.

### مثال

لو آخر زوج (10:00,102) اقرأ كل وقت أحدث أو نفس الوقت وid أكبر، بترتيب ثابت. ثبّت الحد بعد نجاح التحميل. التعديلات المتأخرة بتوقيت قديم تحتاج overlap مع إزالة التكرار أو سجل تغييرات.

```mermaid
flowchart TD
    A[Read checkpoint] --> B[Read changes]
    B --> C[Merge]
    C --> D{Checks pass?}
    D -->|Yes| E[Advance checkpoint]
    D -->|No| F[Keep checkpoint and investigate]
```

### ملفات التطبيق

[practice.py](practice.py)

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على بيانات التدريب.

```text
[('10:00', 105), ('10:01', 99)]
```

### جرّب بنفسك

النقطة (10:00,102) والصفوف (10:00,101) و(10:00,105) و(10:01,99). اختار الدفعة التالية.

[Quiz 39](../../Quizzes/39.md) · [Assignment 39](../../Assignments/39.md) · [Lab setup](../../START.md)

[← 38](../../Lectures/38-etl-and-elt/README.md) · [All sessions](../../README.md) · [40 →](../../Lectures/40-validation-and-reconciliation/README.md)
