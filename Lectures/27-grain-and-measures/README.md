# 27 · Grain and Measures

Data Warehousing　/　[← 26](../../Lectures/26-warehouse-architecture/README.md) · [All sessions](../../README.md) · [28 →](../../Lectures/28-star-and-snowflake/README.md)

## كل صف في Table المبيعات بيمثل إيه بالظبط؟

الـGrain جملة بتحدد معنى الصف قبل اختيار الـColumns. الـFact بيسجل حدث أو قياس، والـDimensions بتوصف مين وإمتى وفين. اختار العملية ثم المستوى ثم الأبعاد ثم المقاييس المتوافقة معاه.

## The grain test

قبل ما أكتب Fact بقول بصوت عالي «كل Row هنا بيعبر عن بند واحد في Order». بعدين بعدّي على كل عمود وأسأل هل القيمة دي بتخص البند ده لوحده؟ لو الإجابة لأ، غالبًا هتتكرر وهتعمل تضخيم في الـSUM.

طلب فيه بند بـ100 وبند بـ20 وشحن 12. لو سجلت قيمة الطلب 120 على السطرين هتجمع 240. ولو سجلت الشحن كامل على السطرين هتجمع 24. قدامك تخزن الشحن في Fact على مستوى الطلب، أو توزعه بقاعدة واضحة لو محتاج تحليل الربحية لكل منتج.

لما توزع مبلغ 10 على 3 بنود متساوية وتقرّب لخانتين، 3.33 في 3 يطلع 9.99. وزّع القرش الباقي بطريقة ثابتة زي أول بند حسب line_no. اكتب Test يقارن المجموع بالطلب الأصلي بعد التقريب.

### Worked example

قيمة السطر Additive تتجمع، رصيد آخر اليوم Semi-additive يتجمع عبر الحسابات في نفس اللحظة، والنسبة Non-additive. متوسط سعر الوحدة الصحيح إجمالي الإيراد على إجمالي الوحدات.

### Try it yourself

وزع شحن 12 على سطرين قيمتهم 100 و20 بنسبة القيمة وتحقق من الناتج.

<details>
<summary>Show walkthrough</summary>

الأول 10 والتاني 2. اجمع الشحن للتأكد إنه 12. لو مجموع القيم صفر لازم قاعدة بديلة متفق عليها.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 07](../../Quizzes/07.md) · [Module assignment · 05](../../Assignments/05.md)

[← 26](../../Lectures/26-warehouse-architecture/README.md) · [All sessions](../../README.md) · [28 →](../../Lectures/28-star-and-snowflake/README.md)
