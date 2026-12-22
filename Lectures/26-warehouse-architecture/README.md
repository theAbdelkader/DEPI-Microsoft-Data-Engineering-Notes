# 26 · Warehouse Architecture

Data Warehousing　/　[← 25](../../Lectures/25-mongodb-documents-and-aggregation/README.md) · [All sessions](../../README.md) · [27 →](../../Lectures/27-grain-and-measures/README.md)

## ليه الـView مش كفاية لإعادة بناء تقرير السنة اللي فاتت؟

الـWarehouse موجه لموضوعات زي البيع، بيوحّد مصادر مختلفة، وبيحتفظ ببعد زمني وبيانات مستقرة للتحليل. الـView العادية بتقرأ حالة المصدر المتاحة. لو المصدر حذف التاريخ مش هتقدر ترجعله بمجرد استعلام.

### مثال

في Three-tier عندي تخزين وتحميل تحت، طبقة تحليل OLAP في النص، وتقارير فوق. Kimball بيبدأ بموديلات أبعاد متوافقة للعمليات، وInmon بمستودع مؤسسي متكامل وبعده Data Marts.

```mermaid
flowchart TD
    A[Operational systems] --> B[ETL]
    B --> C[Warehouse]
    C --> D[OLAP]
    D --> E[Reports]
    D --> F[Ad hoc analysis]
```

### جرّب بنفسك

صمّم مسار لتحليل مبيعات فرعين برموز عملات مختلفة.

[Quiz 26](../../Quizzes/26.md) · [Assignment 26](../../Assignments/26.md) · [Lab setup](../../START.md)

[← 25](../../Lectures/25-mongodb-documents-and-aggregation/README.md) · [All sessions](../../README.md) · [27 →](../../Lectures/27-grain-and-measures/README.md)
