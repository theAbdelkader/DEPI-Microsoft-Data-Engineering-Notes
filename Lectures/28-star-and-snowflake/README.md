# 28 · Star and Snowflake

Data Warehousing　/　[← 27](../../Lectures/27-grain-and-measures/README.md) · [All sessions](../../README.md) · [29 →](../../Lectures/29-fact-table-patterns/README.md)

## أحط المدينة والمحافظة في نفس البعد؟

في Star الـFact في النص وحواليه أبعاد وصفية. في Snowflake جزء من البعد بيتفصل لجداول مرتبطة لتقليل تكرار الصفات، فبتزيد الـJoins. الاختيار بيعتمد على سهولة الاستعلام وإدارة التغيير.

### مثال

Conformed Dimension زي تعريف منتج موحد بين البيع والمرتجعات. Role-playing يعني نفس بُعد التاريخ بيتستخدم لتاريخ الطلب وتاريخ التسليم بمفتاحين مختلفين. اربط كل دور باسم مستقل.

```mermaid
flowchart TD
    A[Customer] --> F[Fact orders]
    B[Order date] --> F
    C[Delivery date] --> F
    D[Date dimension] -.-> B
    D -.-> C
```

### جرّب بنفسك

ارسم Fact فيها عميل وتاريخ طلب وتاريخ تسليم مع طلب لسه متسلمش.

[Quiz 28](../../Quizzes/28.md) · [Assignment 28](../../Assignments/28.md) · [Lab setup](../../START.md)

[← 27](../../Lectures/27-grain-and-measures/README.md) · [All sessions](../../README.md) · [29 →](../../Lectures/29-fact-table-patterns/README.md)
