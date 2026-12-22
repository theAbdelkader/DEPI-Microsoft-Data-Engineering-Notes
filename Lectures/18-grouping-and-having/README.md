# 18 · Grouping and Having

SQL and Database Management　/　[← 17](../../Lectures/17-nulls-and-aggregation/README.md) · [All sessions](../../README.md) · [19 →](../../Lectures/19-joins-and-fanout/README.md)

## عايز عملاء دفعوا مرتين على الأقل. أفلتر قبل الجمع ولا بعده؟

ترتيب التفكير المنطقي FROM ثم WHERE ثم GROUP BY ثم HAVING ثم SELECT ثم ORDER BY. المفتاح في GROUP BY بيحدد صف النتيجة بيمثل إيه. ده مختلف عن خطة التنفيذ الفعلية.

## Build groups by hand

تخيّل الـGROUP BY كإنك بتقسم الـRows لكذا كومة. قبل فلترة الحالة عميل 1 عنده 120 و40 و80، عميل 2 عنده 80 وعميل 3 عنده مبلغ ناقص. أول ما أفلتر paid، كومة 3 بتختفي خالص، ومش هتتحول لصفر تلقائي.

دلوقتي لكل كومة نتيجة واحدة. أقدر أعرض customer_id لأنه معروف، وSUM(amount) لأنه رقم واحد. لكن لو عرضت day لوحده للعميل 1 هختار يوم 1 ولا 3؟ عشان كده لو عايز آخر يوم استخدم MAX(day)، ولو عايز تفصيل يومي زوّد day في الـGROUP BY.

نقطة بتفرق في التقارير. WHERE amount>=100 بيسيب الطلب 101 بس قبل الجمع. HAVING SUM(amount)>=100 على المدفوع بيسيبلنا العميل 1 بكل طلباته المدفوعة. نفس العميل هيظهر بس الإيراد هيتغير من 120 إلى 200.

### Worked example

استبعد غير المدفوع الأول، جمّع حسب العميل وبعدين طبّق HAVING COUNT(*) >= 2. عميل 1 دفع مرتين بإجمالي 200. لو جمعت كل الحالات هتجيب 240.

### Lab files

[mysql8.sql](mysql8.sql) · [postgresql.sql](postgresql.sql) · [sql-server.sql](sql-server.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الـTables مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
SELECT customer_id, COUNT(*) AS n, SUM(amount) AS revenue
FROM orders WHERE status='paid'
GROUP BY customer_id HAVING COUNT(*) >= 2;
```

الناتج المتوقع بنفس ترتيب الـColumns في نسخة PostgreSQL

```text
(1, 2, 200)
```

### Query walkthrough

الـQueries دي بالنتايج على نفس الـFixture. افتح [workshop.sql](workshop.sql) وشغّله لوحده في اتصال PostgreSQL جديد. جرب تتوقع عدد الـRows قبل كل خطوة.

#### Filter orders

```sql
SELECT customer_id,SUM(amount) AS total FROM orders
WHERE status='paid' AND amount>=100 GROUP BY customer_id;
```

| customer_id | total |
|---|---|
| 1 | 120 |

الـ80 خرجت قبل الجمع.

#### Filter groups

```sql
SELECT customer_id,SUM(amount) AS total FROM orders
WHERE status='paid' GROUP BY customer_id HAVING MAX(amount)>=100;
```

| customer_id | total |
|---|---|
| 1 | 200 |

الـ80 دخلت لأن الفلتر اتطبق على المجموعة في الآخر.

### Try it yourself

اعرض الأيام اللي إيرادها المدفوع أكبر من 100 وعدّ عملاءها الفريدين.

<details>
<summary>Show walkthrough</summary>

فلتر paid واجمع حسب day واستخدم HAVING SUM(amount)>100 وCOUNT(DISTINCT customer_id). يوم 1 يناير فقط، 200 وعميلين.

نفّذ بعد إنشاء جداول الجلسة.

```sql
SELECT day, COUNT(DISTINCT customer_id) AS buyers, SUM(amount) AS revenue
FROM orders WHERE status='paid'
GROUP BY day HAVING SUM(amount)>100;
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 05](../../Quizzes/05.md) · [Module assignment · 03](../../Assignments/03.md)

[← 17](../../Lectures/17-nulls-and-aggregation/README.md) · [All sessions](../../README.md) · [19 →](../../Lectures/19-joins-and-fanout/README.md)
