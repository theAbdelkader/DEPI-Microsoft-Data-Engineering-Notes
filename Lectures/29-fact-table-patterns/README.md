# 29 · Fact Table Patterns

Data Warehousing　/　[← 28](../../Lectures/28-star-and-snowflake/README.md) · [All sessions](../../README.md) · [30 →](../../Lectures/30-scd-and-olap/README.md)

## تقرير مخزون آخر الشهر ينفع يتبني زي سجل البيع؟

Transactional بيسجل كل حركة. Periodic Snapshot بيسجل الحالة كل فترة حتى لو مفيش حركة. Accumulating Snapshot صف بيتحدث مع مراحل عملية ممتدة. Factless Fact بيسجل حدوث علاقة أو حدث من غير مقياس رقمي.

## Events versus snapshots

مخزون أول اليوم 10، استلمت 5 وبعت 3. في Transaction Fact عندي حركتين (+5 و−3). في Snapshot آخر اليوم عندي صف واحد فيه 12. الاتنين صح وكل واحد بيجاوب على سؤال مختلف.

لو عايز أعرف الرصيد الساعة 2، لقطة آخر اليوم مش كفاية. محتاج رصيد بداية وأوقات الحركات لحد الساعة 2. لو عايز متوسط رصيد الإغلاق خلال شهر محتاج أيام مفيهاش أي حركة كمان، وإلا الأيام الهادية هتختفي من المقام.

الـAccumulating Snapshot بتعيش مع العملية. تذكرة اتفتحت 10 واتسندت 11 واتقفلت 14. وقت الانتظار ساعة وزمن الحل من الإسناد 3. لو اتفتحت تاني، تحديث آخر وقت إغلاق لوحده هيخفي دورة كاملة. خزن History للأحداث جنب الملخص لو محتاج كل دورة.

### Worked example

طلب اتعمل يوم 1 واتشحن 3 واتسلم 6. صف متابعة واحد بثلاث تواريخ يسهّل حساب 5 أيام. لو محتاج كل محاولات التوصيل احتفظ كمان بTable أحداث منفصل.

### Try it yourself

اختار نوع Fact لحضور محاضرة ورصيد ليلي وتاريخ حالة تذكرة حتى الإغلاق.

<details>
<summary>Show walkthrough</summary>

الحضور Factless بمفتاح الطالب والمحاضرة، الرصيد Periodic لكل حساب وليلة، التذكرة Accumulating لو المطلوب معالم الرحلة في صف واحد.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 07](../../Quizzes/07.md) · [Module assignment · 05](../../Assignments/05.md)

[← 28](../../Lectures/28-star-and-snowflake/README.md) · [All sessions](../../README.md) · [30 →](../../Lectures/30-scd-and-olap/README.md)
