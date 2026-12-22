# 30 · SCD and OLAP

Data Warehousing　/　[← 29](../../Lectures/29-fact-table-patterns/README.md) · [All sessions](../../README.md) · [31 →](../../Lectures/31-numpy-arrays/README.md)

## العميل انتقل من القاهرة للجيزة. مبيعاته القديمة تتحسب فين؟

في SCD1 بنكتب فوق القيمة القديمة. SCD2 بنقفل النسخة القديمة ونفتح واحدة بمفتاح Surrogate جديد لنفس الـBusiness Key. SCD3 بيحتفظ بعدد محدود من القيم السابقة في أعمدة. اختار حسب سؤال التقرير.

## Build a timeline

نفس customer_id=7 ظهر بالقاهرة يوم 1 يناير وبالجيزة يوم 1 مارس. في Type 2 هيدخل مرتين بمفتاحين داخليين مثلًا 81 و92. الـFact بتخزن المفتاح اللي كان صالح وقت الحدث. لو ربطت على 7 بس كل بيع هيتكرر مرتين.

بكتب الفترة بداية شاملة ونهاية مفتوحة. أول نسخة يوم 1 يناير لحد قبل 1 مارس. التانية من أول 1 مارس ونهايتها NULL. الشرط تاريخ الحدث أكبر من أو يساوي البداية وأقل من النهاية أو النهاية فاضية، مع أقواس حوالين جزء النهاية عشان الـOR.

لو خبر انتقال فبراير وصل بعد ما سجلت مارس، اقفل يناير عند فبراير وافتح نسخة من فبراير لمارس. راجع الـFacts اللي تاريخها في فبراير بس. في الـOLAP اعمل Slice على المدينة وبعدين Drill-down من الشهر للأيام وشوف النقل اتعمل على الفترة الصح.

### Worked example

نسخة القاهرة صالحة من 1 يناير لحد بداية 1 مارس حصريًا. الجيزة تبدأ 1 مارس. اربط بتاريخ الحدث داخل [start,end). في OLAP بنعمل Roll-up للشهر وDrill-down لليوم وSlice لمدينة. ROLAP بيقرأ علاقات وMOLAP بيعتمد على مكعبات.

### Query walkthrough

الـQueries دي بالنتايج على نفس الـFixture. افتح [workshop.sql](workshop.sql) وشغّله لوحده في اتصال PostgreSQL جديد. جرب تتوقع عدد الـRows قبل كل خطوة.

#### As of join

```sql
WITH events AS (
 SELECT 7 AS customer_id,'2026-02-28' AS event_day
 UNION ALL SELECT 7,'2026-03-01')
SELECT e.event_day,d.sk,d.city FROM events e LEFT JOIN history d
 ON e.customer_id=d.customer_id AND e.event_day>=d.valid_from
 AND (e.event_day<d.valid_to OR d.valid_to IS NULL)
ORDER BY e.event_day;
```

| event_day | sk | city |
|---|---|---|
| 2026-02-28 | 81 | Cairo |
| 2026-03-01 | 92 | Giza |

لو بدلنا علامة أصغر بـأصغر أو يساوي، 1 مارس هيظهر مرتين.

### Try it yourself

اختبر انتقال منتصف الليل وسجلات متداخلة لنفس العميل.

<details>
<summary>Show walkthrough</summary>

قبل الحد بثانية النسخة القديمة وعند الحد الجديدة. كل حدث لازم يطابق نسخة واحدة. صفر يعني فجوة وأكتر من واحدة تداخل.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 07](../../Quizzes/07.md) · [Module assignment · 05](../../Assignments/05.md)

[← 29](../../Lectures/29-fact-table-patterns/README.md) · [All sessions](../../README.md) · [31 →](../../Lectures/31-numpy-arrays/README.md)
