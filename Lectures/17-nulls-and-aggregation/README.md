# 17 · Nulls and Aggregation

SQL and Database Management　/　[← 16](../../Lectures/16-select-and-filtering/README.md) · [All sessions](../../README.md) · [18 →](../../Lectures/18-grouping-and-having/README.md)

## ليه متوسط نفس الـColumn بيطلع 80 مرة و64 مرة؟

NULL معناها غير معلوم. استخدم IS NULL. COUNT(*) بيعد كل الـRows وCOUNT(amount) القيم المعروفة. AVG بيتجاهل الناقص، وCOALESCE بيختار أول قيمة معروفة. CASE بيسمح تربط الحساب بشرط.

## The missing sale that turned into zero

في التقرير عندي خانة اسمها «متوسط المبالغ المسجلة». النهارده سجلت 10 عمليات، منهم 8 مبالغ موجودة بمجموع 800 واتنين ناقصين. لو حسبت 800 على 8 هيطلع 100. لو قسمت على العشرة هيطلع 80. ينفع أقول إن المبيعات نزلت 20%؟ لسه معرفش قيمة العمليتين الناقصتين. القسمة التانية ضمّنت افتراض إنهم مجانًا.

أحسن طريقة تخلي القارئ ياخد باله إنك تعرض النتيجة ومعاها حجم المعلومات اللي اتبنت عليها. حط عدد الـRows الكلي وعدد المبالغ المعروفة والفرق بينهم. في الـQuery دي جرّب تشوف كل Status لوحدها على عينة التدريب.

```sql
SELECT status,
       COUNT(*) AS orders_seen,
       COUNT(amount) AS known_amounts,
       COUNT(*) - COUNT(amount) AS missing_amounts,
       SUM(amount) AS known_total,
       AVG(1.0 * amount) AS known_average
FROM orders
GROUP BY status
ORDER BY status;
```

الـpending عنده طلب واحد بس، وقيمة معروفة صفر من حيث العدد. مجموع المبالغ نفسه NULL. لو طلع على الشاشة 0 بدل NULL، ممكن حد يفسّر إن فيه طلب مجاني. اختار Label زي «المبلغ لسه مش معروف» في طبقة العرض لو ده اللي الحالة معناها.

### Three empty-looking results

شغّل COUNT وSUM من غير GROUP BY على شرط مستحيل زي id=-1. هتشوف Row فيها Count صفر وSum فاضية. ضيف GROUP BY status على نفس الفلتر. المرادي مش هتشوف أي Rows لأن مفيش مجموعة تتكون. الفرق ده مهم في الـPython اللي بيقرأ الـResult، فيه فرق بين إنه يلاقي Row جواها None وإن fetchone نفسها ترجع None.

لو محتاج تظهر كل الحالات حتى لو مفيش طلبات، ابدأ من Reference Table فيها قائمة الحالات واعمل LEFT JOIN. استخدم COUNT لمفتاح الطلب بدل النجمة. ولسه محتاج تفرق بين مجموعة ملهاش ولا طلب وبين مجموعة فيها طلب بس المبلغ مجهول. التفرقة دي بنعملها بخانتين للأعداد زي اللي فوق، مش بكلمة COALESCE لوحدها.

## Three-valued logic

كنت متوقع إن amount <> 80 ترجع كل حاجة غير الـ80، لكن 104 مش بيظهر. ده لأن مقارنة حاجة مجهولة برقم ناتجها UNKNOWN. الـWHERE بتعدّي TRUE بس. حتى NOT UNKNOWN لسه UNKNOWN.

اقسم الـRows بإيدك. 102 و105 بيساووا 80. 101 و103 مختلفين. 104 محتاج IS NULL لو عايزه يدخل. لو طلبت COUNT(DISTINCT amount) هتلاقي 3 مبالغ معروفة لأن الـ80 متكرر والقيمة الناقصة مش داخلة.

فيه فرق بين إني أعمل COALESCE جوه AVG وإني أعملها بعد AVG. جوه الدالة أنا بدخل صف بقيمة صفر في المقام. براها أنا بسيب المتوسط يتعمل على المعروف وبحدد أعرض إيه لو مفيش ولا رقم. لازم تعريف الـMetric يحسم القرار.

### Worked example

كل الحالات مجموعها المعروف 320. القسمة على 4 تدي 80، واستبدال الناقص بصفر يقسم على 5 ويدي 64. الاتنين مختلفين عن متوسط المدفوع. عشرّي البسط قبل القسمة الصحيحة.

### Lab files

[mysql8.sql](mysql8.sql) · [postgresql.sql](postgresql.sql) · [sql-server.sql](sql-server.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الـTables مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
SELECT COUNT(*) AS n, COUNT(amount) AS known,
       AVG(1.0*amount) AS mean_known, AVG(1.0*COALESCE(amount,0)) AS mean_zero
FROM orders;
```

الناتج المتوقع بنفس ترتيب الـColumns في نسخة PostgreSQL

```text
(5, 4, 80.0, 64.0)
```

### Query walkthrough

الـQueries دي بالنتايج على نفس الـFixture. افتح [workshop.sql](workshop.sql) وشغّله لوحده في اتصال PostgreSQL جديد. جرب تتوقع عدد الـRows قبل كل خطوة.

#### Three cases

```sql
SELECT id, CASE WHEN amount=80 THEN 'equal'
    WHEN amount<>80 THEN 'different' ELSE 'unknown' END AS result
FROM orders ORDER BY id;
```

| id | result |
|---|---|
| 101 | different |
| 102 | equal |
| 103 | different |
| 104 | unknown |
| 105 | equal |

لما الشرطين ميطلعوش True بنوصل للـELSE.

#### Different denominators

```sql
SELECT AVG(amount) AS known, AVG(COALESCE(amount,0)) AS zero_filled,
COUNT(DISTINCT amount) AS unique_values FROM orders;
```

| known | zero_filled | unique_values |
|---|---|---|
| 80.0 | 64.0 | 3 |

عدد القيم المختلفة ملوش علاقة بعدد العمليات الفريدة.

### Try it yourself

احسب عدد الناقص ونسبة اكتمال المبلغ من غير قسمة على صفر.

<details>
<summary>Show walkthrough</summary>

COUNT(*) - COUNT(amount) = 1. استخدم 100.0 * COUNT(amount) / NULLIF(COUNT(*),0) فتطلع 80%.

نفّذ بعد إنشاء جداول الجلسة.

```sql
SELECT COUNT(*)-COUNT(amount) AS missing,
       100.0*COUNT(amount)/NULLIF(COUNT(*),0) AS pct
FROM orders;
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 04](../../Quizzes/04.md) · [Module assignment · 03](../../Assignments/03.md)

[← 16](../../Lectures/16-select-and-filtering/README.md) · [All sessions](../../README.md) · [18 →](../../Lectures/18-grouping-and-having/README.md)
