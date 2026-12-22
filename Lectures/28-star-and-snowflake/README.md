# 28 · Star and Snowflake

Data Warehousing　/　[← 27](../../Lectures/27-grain-and-measures/README.md) · [All sessions](../../README.md) · [29 →](../../Lectures/29-fact-table-patterns/README.md)

## أحط المدينة والمحافظة في نفس البعد؟

في Star الـFact في النص وحواليه أبعاد وصفية. في Snowflake جزء من البعد بيتفصل لجداول مرتبطة لتقليل تكرار الصفات، فبتزيد الـJoins. الاختيار بيعتمد على سهولة الـQuery وإدارة التغيير.

## Two clocks in one fact

طلب اتعمل 31 يناير واتسلم 2 فبراير. لو حد قال «مبيعات فبراير» اسأله على تاريخ الطلب ولا التسليم. في الـStar بحط order_date_key وdelivery_date_key، والاتنين بيرجعوا لنفس التقويم بس بدورين مختلفين.

سمّي أول نسخة من dim_date في الـQuery باسم ordered والتانية delivered. لو عملت INNER JOIN على الاتنين، الطلبات اللي متسلمتش هتختفي حتى لو التقرير أصلًا عن الطلبات الجديدة. اختار LEFT للدور الاختياري وراجع فلتر الشهر موجود على alias مين.

في Snowflake ممكن أفصل Product Category عن Product. ده يقلّل تكرار اسم الـCategory بس بيزود خطوة في كل Query محتاجاها. لو بتشارك أبعاد بين Sales وReturns اتأكد إن المنتج بنفس الـKey ونفس التعريف الزمني في الناحيتين.

### Worked example

Conformed Dimension زي تعريف منتج موحد بين البيع والمرتجعات. Role-playing يعني نفس بُعد التاريخ بيتستخدم لتاريخ الطلب وتاريخ التسليم بمفتاحين مختلفين. اربط كل دور باسم مستقل.

```mermaid
flowchart TD
    A[Customer] --> F[Fact orders]
    B[Order date] --> F
    C[Delivery date] --> F
    D[Date dimension] -.-> B
    D -.-> C
```

### Try it yourself

ارسم Fact فيها عميل وتاريخ طلب وتاريخ تسليم مع طلب لسه متسلمش.

<details>
<summary>Show walkthrough</summary>

fact_orders(customer_key,order_date_key,delivery_date_key,amount). البعدين المنطقيين للتاريخ يرجعوا لنفس dim_date. استخدم قيمة غير منطبق متفق عليها أو NULL مع LEFT JOIN.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 07](../../Quizzes/07.md) · [Module assignment · 05](../../Assignments/05.md)

[← 27](../../Lectures/27-grain-and-measures/README.md) · [All sessions](../../README.md) · [29 →](../../Lectures/29-fact-table-patterns/README.md)
