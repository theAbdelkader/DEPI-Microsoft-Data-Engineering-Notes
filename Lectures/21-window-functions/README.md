# 21 · Window Functions

SQL and Database Management　/　[← 20](../../Lectures/20-subqueries-and-ctes/README.md) · [All sessions](../../README.md) · [22 →](../../Lectures/22-transactions-and-isolation/README.md)

## أجيب ترتيب كل طلب وأفضل شايف تفاصيله إزاي؟

الـWindow بتحسب على مجموعة من غير اختصار الـRows. PARTITION BY بيبدأ مجموعة مستقلة وORDER BY بيحدد الترتيب داخلها. ROW_NUMBER رقم فريد، RANK بيسيب فجوة بعد التعادل وDENSE_RANK لأ.

## Partition order and frame

بفك الـOVER لثلاث أسئلة. مين الـRows اللي أقارن بيها؟ ده PARTITION BY. مين ييجي الأول؟ ده ORDER BY جوه الـWindow. أستخدم أنهي جزء من المجموعة للحساب الحالي؟ ده الـFrame في الدوال اللي بتدعمه.

لو بحسب Running Total لكل عميل، طلبات 1 هتبدأ 120 وبعدها 200. عميل 2 هيبدأ من 80. لو شلت الـPartition هحصل على إجمالي الشركة 120 ثم 200 ثم 280. لو رتّبت باليوم بس، يوم 1 فيه دفعتين. RANGE لحد الصف الحالي ممكن يجمع المتعادلين مع بعض ويعرض 200 للاتنين.

عايز آخر Order لكل عميل؟ اعمل ROW_NUMBER بترتيب day DESC وid DESC داخل العميل. حطها في CTE وبعدها فلتر rn=1 من بره. ترتيب العرض النهائي محتاج ORDER BY مستقل. لو عايز كل طلبات آخر يوم استخدم RANK على اليوم بس.

### Worked example

للقيم 120 و80 و80 و40، الرتب 1 و2 و2 و4، والـDense آخرها 3. LAG يرجع السابق وLEAD التالي. للتراكم صف بصف حدد ROWS وترتيب فريد.

### Lab files

[mysql8.sql](mysql8.sql) · [postgresql.sql](postgresql.sql) · [sql-server.sql](sql-server.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الـTables مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
SELECT id, amount,
       RANK() OVER(ORDER BY amount DESC) AS price_rank,
       LAG(amount) OVER(ORDER BY day,id) AS previous_amount,
       SUM(amount) OVER(ORDER BY day,id ROWS UNBOUNDED PRECEDING) AS running
FROM orders WHERE status='paid' ORDER BY day,id;
```

الناتج المتوقع بنفس ترتيب الـColumns في نسخة PostgreSQL

```text
(101, 120, 1, NULL, 120)
(102, 80, 2, 120, 200)
(105, 80, 2, 80, 280)
```

### Query walkthrough

الـQueries دي بالنتايج على نفس الـFixture. افتح [workshop.sql](workshop.sql) وشغّله لوحده في اتصال PostgreSQL جديد. جرب تتوقع عدد الـRows قبل كل خطوة.

#### Ties

```sql
SELECT id,amount,ROW_NUMBER() OVER(ORDER BY amount DESC,id) AS rn,
 RANK() OVER(ORDER BY amount DESC) AS rnk,
 DENSE_RANK() OVER(ORDER BY amount DESC) AS dense
FROM orders WHERE amount IS NOT NULL ORDER BY amount DESC,id;
```

| id | amount | rn | rnk | dense |
|---|---|---|---|---|
| 101 | 120 | 1 | 1 | 1 |
| 102 | 80 | 2 | 2 | 2 |
| 105 | 80 | 3 | 2 | 2 |
| 103 | 40 | 4 | 4 | 3 |

هنا ضمينا الملغي عشان نوضح الفجوة في الرتب فقط.

#### Frame

```sql
SELECT id,day,SUM(amount) OVER(ORDER BY day RANGE UNBOUNDED PRECEDING) AS by_day,
 SUM(amount) OVER(ORDER BY day,id ROWS UNBOUNDED PRECEDING) AS by_row
FROM orders WHERE status='paid' ORDER BY day,id;
```

| id | day | by_day | by_row |
|---|---|---|---|
| 101 | 2026-01-01 | 200 | 120 |
| 102 | 2026-01-01 | 200 | 200 |
| 105 | 2026-01-03 | 280 | 280 |

قارن أول رقم في الـColumnين. الاتنين في يوم واحد.

#### Latest per customer

```sql
WITH numbered AS (
 SELECT id,customer_id,ROW_NUMBER() OVER(
 PARTITION BY customer_id ORDER BY day DESC,id DESC) AS rn
 FROM orders WHERE status='paid')
SELECT id,customer_id FROM numbered WHERE rn=1 ORDER BY customer_id;
```

| id | customer_id |
|---|---|
| 105 | 1 |
| 102 | 2 |

الـROW_NUMBER اتعمل بعد فلترة paid. جرّب تقديم فلتر الرتبة على فلتر الحالة باستخدام CTE.

### Try it yourself

احسب إجمالي المدفوع التراكمي بترتيب اليوم ثم الطلب وفرق كل مبلغ عن السابق.

<details>
<summary>Show walkthrough</summary>

SUM(amount) OVER(ORDER BY day,id ROWS UNBOUNDED PRECEDING) يدي 120 و200 و280. فرق LAG يدي NULL و‎-40 و0.

نفّذ بعد إنشاء جداول الجلسة.

```sql
SELECT id, SUM(amount) OVER(ORDER BY day,id ROWS UNBOUNDED PRECEDING) AS running,
       amount-LAG(amount) OVER(ORDER BY day,id) AS delta
FROM orders WHERE status='paid' ORDER BY day,id;
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 05](../../Quizzes/05.md) · [Module assignment · 03](../../Assignments/03.md)

[← 20](../../Lectures/20-subqueries-and-ctes/README.md) · [All sessions](../../README.md) · [22 →](../../Lectures/22-transactions-and-isolation/README.md)
