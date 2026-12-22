# 28 · Star and Snowflake

Data Warehousing　/　[← 27](../../Lectures/27-grain-and-measures/README.md) · [All sessions](../../README.md) · [29 →](../../Lectures/29-fact-table-patterns/README.md)

## أحط المدينة والمحافظة في نفس البعد؟

في Star الـFact في النص وحواليه أبعاد وصفية. في Snowflake جزء من البعد بيتفصل لجداول مرتبطة لتقليل تكرار الصفات، فبتزيد الـJoins. الاختيار بيعتمد على سهولة الـQuery وإدارة التغيير.

## Design a star around a question

المطلوب «عايز أعرف مبيعات كل Category في كل محافظة، ومتوسط زمن التوصيل حسب شهر الطلب». قبل ما أرسم خط واحد هفصل السؤالين. أول واحد محتاج منتج، فمستوى البند منطقي. التاني بيتكلم عن زمن توصيل Order. لو كل بنود الطلب بتتسلم مع بعض، تكرار الزمن على كل بند ممكن يغيّر المتوسط.

تخيّل Order اتسلم في يوم واحد وعليه 9 منتجات مختلفة، وOrder تاني اتسلم في 5 أيام وعليه منتج واحد. لو عملت AVG على سطور البيع هتحسب (9 × 1 + 5) على 10 وتطلع 1.4 يوم. العميل اللي طلب 9 منتجات أخد وزن 9 عملاء. لو المطلوب متوسط زمن الطلب يبقى (1 + 5) على 2 ويساوي 3 أيام.

### Two facts sharing dimensions

```mermaid
flowchart TD
    P[Product] --> S[Sales lines]
    C[Customer] --> S
    C --> D[Order delivery]
    T[Calendar] --> S
    T --> D
    G[Shipping area] --> S
    G --> D
```

ممكن تعمل Fact للمبيعات على مستوى البند وFact للتوصيل على مستوى الطلب، ويستخدموا نفس تعريف العميل والتقويم والمنطقة. لو الشحنة الواحدة بتتجزأ على أكتر من عربية، راجع السؤال. هل المطلوب وقت أول شحنة ولا اكتمال الطلب؟ وقتها ممكن تبدأ من Fact لكل Shipment وتطلع منها ملخص الطلب.

### Think about the geography

المحافظة اللي العميل ساكن فيها مش لازم تكون نفس المحافظة اللي الطلب راحلها. ممكن عميل في القاهرة يطلب هدية لحد في المنصورة. لو التقرير هدفه تقييم زمن شركة الشحن، استخدم عنوان الشحن وقت التسليم. لو هدفه دراسة العملاء، ممكن تحتاج عنوان العميل. عمود اسمه city بس من غير تحديد دوره بيخلّي الغلط سهل في الاتنين.

لو المحافظة جزء من DimShippingArea ومش محتاج تربطها بجداول تانية عشان تجيب اسمها، الـStar بتقلل عدد الـJoins للقارئ. لو عندك Hierarchy جغرافي بيتدار مستقل وعايز مرجع مركزي للبلاد والمحافظات، فصل المستويات على طريقة Snowflake ممكن يفيد. جرّب تكتب Query فعلية للاتنين وعدّ عدد الخطوات اللي المحلل هيحتاجها عشان يجاوب أول سؤال.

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
