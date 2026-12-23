# 21 · Window Functions

SQL and Database Management　/　[← 20](../../Lectures/20-subqueries-and-ctes/README.md) · [All sessions](../../README.md) · [22 →](../../Lectures/22-transactions-and-isolation/README.md)

> أمثلة orders وcustomers في أول المحاضرة على جداول التدريب بتاعة PostgreSQL. افتح postgresql.sql من نفس الفولدر في اتصال تدريب جديد ونفّذ جزء إنشاء الجداول والصفوف الأول. معمل SQLite في آخر الدرس مستقل.

## اكتب المجموع جنب كل طلب من غير ما تخفي الطلبات

على ورقة اكتب العميل الأول ودفعته الأولى مية وعشرين ودفعة تانية بتمانين. لو عملت GROUP BY على العميل هتطلع بميتين في سطر، لكن صاحب المحل عايز قدام كل دفعة يعرف هي كام من إجمالي العميل. محتاج تفضل شايف السطرين ونكتب جنب كل واحد الميتين. هنا بنستخدم Window Function.

```sql
SELECT id, customer_id, amount,
       SUM(amount) OVER (PARTITION BY customer_id) AS client_total,
       SUM(amount) OVER (
         PARTITION BY customer_id ORDER BY day, id
         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_total
FROM orders
WHERE status = 'paid'
ORDER BY customer_id, day, id;
```

أول OVER بتحدد هنفتح الشباك على مين. كل عميل حسابه مستقل. معندناش ترتيب جوه أول شباك فالمجموع على كل مجموعة. الشباك التاني جواه ترتيب حسب اليوم ثم رقم الطلب. كلمة ROWS هنا بتقول عد سطور فعلية من أول المجموعة لحد السطر الحالي. أول دفعة للعميل الأول هتشوف جنبها إجمالي ميتين وتراكمي مية وعشرين. تاني دفعة هتشوف ميتين وميتين. أول دفعة للعميل التاني هتلاقي الحساب بدأ من جديد.

الترتيب جوه الشباك بيتحكم في طريقة الحساب، والترتيب آخر الكلام بيتحكم في شكل عرض النتيجة. جرب تقلب ترتيب العرض بس. هتلاقي أرقام التراكم لسه مرتبطة بنفس الطلبات. لو قلبت ترتيب الحساب نفسه، إنت بتجاوب على سؤال مختلف.

جرب تحط الطلبين في نفس اليوم واحذف رقم الطلب من ترتيب الحساب على الورقة. مين فيهم الأول؟ مفيش معلومة كفاية تحسم. لو عايز ترتيب زمني حقيقي جيب وقت أدق. رقم الطلب كاسر تعادل ينفع عشان النتيجة تتكرر، بس مش دليل على وقت الدفع إلا لو اتفقت مع المصدر.

## أجيب ترتيب كل طلب وأفضل شايف تفاصيله إزاي؟

الـWindow بتحسب على مجموعة من غير اختصار الـRows. PARTITION BY بيبدأ مجموعة مستقلة وORDER BY بيحدد الترتيب داخلها. ROW_NUMBER رقم فريد، RANK بيسيب فجوة بعد التعادل وDENSE_RANK لأ.

## A window leaves the row visible

الفرق اللي بيخليني أختار Window بدل GROUP BY هو شكل النتيجة اللي محتاج أسلمها. المدير عايز كل Order جنبها إجمالي العميل ونسبة الطلب منه. لو جمعت حسب العميل هعرف إجماليه، بس هفقد رقم الطلب اللي عايز أعرضه. أقدر أرجع أربط تاني، أو أطلب من الـEngine يحسب الإجمالي لكل مجموعة ويحطه جنب كل صف منها.

```sql
WITH shares AS (
    SELECT customer_id, id, amount,
           SUM(amount) OVER (PARTITION BY customer_id) AS customer_total
    FROM orders
    WHERE status = 'paid'
)
SELECT customer_id, id, amount, customer_total,
       ROUND(100.0 * amount / NULLIF(customer_total, 0), 2) AS share_pct
FROM shares
ORDER BY customer_id, id;
```

| Customer | Order | Amount | Customer total | Share |
|---|---|---:|---:|---:|
| 1 | 101 | 120 | 200 | 60% |
| 1 | 105 | 80 | 200 | 40% |
| 2 | 102 | 80 | 80 | 100% |

ما تجمعش customer_total في التقرير بعد كده. بص هي موجودة كام مرة للعميل 1. الـWindow كررت الإجمالي عشان تستخدمه في مقارنة كل طلب، ولما تجمع العمود كله هتلاقي 480 بدل 280. بص على كل Column واسأل دي قيمة تخص صف الطلب ولا قيمة معروضة عنده بس؟

### What changes if I add ORDER BY?

لو حطيت ORDER BY day,id جوه OVER للمجموع من غير ما تفكر في الـFrame، ممكن تلاقي الأول بقى 120 بدل 200. ساعتها أنت بتقيس طلبه بالنسبة للي دفعه لحد اللحظة دي. لو عايز إجمالي الفترة كلها متضيفش ترتيب جوه المجموع لمجرد إنك عايز ترتيب في العرض. سيب ترتيب العرض للـSELECT الخارجية.

وفي LAG أول صف لكل عميل ملوش سابق. لو عوّضت NULL بصفر وقلت إن الزيادة 120، انت افترضت إن عنده عملية سابقة قيمتها صفر. لو هدفك متابعة تغير قيمة الشراء بين طلبين، أول طلب ملوش مقارنة. اعرضه كده عشان اللي بيقرأ ميفهمش إن فيه نمو حصل.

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

## اكتشف بداية مجموعة جديدة عن طريق اللي قبلها

```sql
WITH previous AS (
 SELECT id, day, customer_id,
        LAG(day) OVER (PARTITION BY customer_id ORDER BY day,id) AS prev_day
 FROM orders
)
SELECT id, day, prev_day,
       CASE WHEN prev_day IS NULL OR prev_day<>day THEN 1 ELSE 0 END AS first_today
FROM previous ORDER BY customer_id, day, id;
```

في أول سطر لكل عميل مش هتلاقي يوم سابق. بعد كده لو اليوم اتغير هنعلّم إنه أول طلب لليوم الجديد. في ملف التدريب كل عميل طلب مرة واحدة على الأكثر في اليوم الواحد، فهتلاقي كل السطور واخدة واحد. عشان تختبر حالة الصفر ضيف على الورقة طلب لنفس الشخص في نفس اليوم برقم أعلى. اليوم السابق هيطابق اليوم الحالي في السطر المضاف بس.

لو عايز تحدد جلسات استخدام تطبيق وبين كل جلسة والتانية أكتر من نص ساعة، نفس الفكرة تنفع مع توقيت دقيق. هات الوقت السابق، احسب الفرق حسب محركك، علّم البداية، وبعدها اجمع علامات البداية تراكميًا لكل مستخدم في طبقة تانية.

## معمل الدوال والأوامر

الأمثلة الجاية معمل مستقل بـSQLite. كل مثال بيبدأ ببيانات التدريب من الأول. تقدر تشغلهم من جذر المشروع بـ`python tools/functions.py 21`. لو بتراجع محرك تاني استخدم ملفات المحاضرة الأصلية فوق، لأن أنواع الأعمدة وأوامر التاريخ والخطط بتختلف.

### ROW_NUMBER

رقم واحد هنا آخر طلب لكل عميل حسب ترتيبنا.

```sql
SELECT id,ROW_NUMBER() OVER(PARTITION BY customer_id ORDER BY day DESC,id DESC) AS rn FROM orders ORDER BY customer_id,rn;
```

<details>
<summary>افتح الناتج بعد ما تجرّب</summary>

```text
id | rn
105 | 1
103 | 2
101 | 3
102 | 1
104 | 1
```

لو عايز تختار الأول بس لفّها في CTE وفلتر من بره.

</details>

### RANK / DENSE_RANK

بعد اتنين متعادلين على التاني، الترتيب التالي أربعة في الأولى وتلاتة في التانية.

```sql
SELECT id,amount,RANK() OVER(ORDER BY amount DESC) AS r,DENSE_RANK() OVER(ORDER BY amount DESC) AS d FROM orders WHERE amount IS NOT NULL ORDER BY amount DESC,id;
```

<details>
<summary>افتح الناتج بعد ما تجرّب</summary>

```text
id | amount | r | d
101 | 120 | 1 | 1
102 | 80 | 2 | 2
105 | 80 | 2 | 2
103 | 40 | 4 | 3
```

لو ضفت id جوه ترتيب الرتبة هتكسر التعادل بدل ما تعرضه.

</details>

### LAG / LEAD

هات المبلغ اللي قبل وبعد السطر عند العميل الأول.

```sql
SELECT id,LAG(amount) OVER(ORDER BY day,id) AS prev,LEAD(amount) OVER(ORDER BY day,id) AS following FROM orders WHERE customer_id=1 ORDER BY day,id;
```

<details>
<summary>افتح الناتج بعد ما تجرّب</summary>

```text
id | prev | following
101 | NULL | 40
103 | 120 | 80
105 | 40 | NULL
```

السابق في البيانات مش شرط يكون امبارح لو فيه أيام ناقصة.

</details>

### FIRST_VALUE / LAST_VALUE

حددنا الشباك كله عشان آخر طلب يبقى آخر واحد في المجموعة حتى عند أول سطر.

```sql
SELECT id,FIRST_VALUE(id) OVER w AS first_order,LAST_VALUE(id) OVER w AS last_order FROM orders WHERE customer_id=1 WINDOW w AS (ORDER BY day,id ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) ORDER BY day,id;
```

<details>
<summary>افتح الناتج بعد ما تجرّب</summary>

```text
id | first_order | last_order
101 | 101 | 105
103 | 101 | 105
105 | 101 | 105
```

من غير تحديد النهاية ممكن LAST_VALUE يرجع الحالي في ترتيب فريد.

</details>

### Moving average

متوسط الطلب الحالي واللي قبله بعد اختيار المدفوع فقط.

```sql
SELECT id,ROUND(AVG(amount) OVER(ORDER BY day,id ROWS BETWEEN 1 PRECEDING AND CURRENT ROW),2) AS last_two FROM orders WHERE status='paid' ORDER BY day,id;
```

<details>
<summary>افتح الناتج بعد ما تجرّب</summary>

```text
id | last_two
101 | 120.0
102 | 100.0
105 | 80.0
```

أول سطر ملوش سابق فالنتيجة على سطر واحد.

</details>

### NTILE

قسمنا السطور المعروفة مجموعتين بحجم متقارب.

```sql
SELECT id,NTILE(2) OVER(ORDER BY amount DESC,id) AS bucket FROM orders WHERE amount IS NOT NULL ORDER BY amount DESC,id;
```

<details>
<summary>افتح الناتج بعد ما تجرّب</summary>

```text
id | bucket
101 | 1
102 | 1
105 | 2
103 | 2
```

الأرقام المتعادلة ممكن تتقسم على مجموعتين.

</details>

## قارن نفس السؤال على تلات محركات

افتح ملف محرك واحد في اتصال تدريب جديد. السكريبت بيجهز الجداول المؤقتة في أوله وبيشغل كل الأسئلة مرقمة، فلو عايز تحل بنفسك نفّذ لحد نهاية INSERT بس. خليك في نفس الاتصال. في MySQL استخدمنا قوائم ثابتة في السؤال التاسع وWindow Function في العاشر عشان ما نفتحش نفس الـTemporary Table مرتين في Query واحدة. صيغة SQL Server هنا بتفترض إصدار بيدعم TRIM زي 2017 أو أحدث.

[PostgreSQL](../../Cheat-Sheets/SQL/postgresql.sql) · [MySQL 8](../../Cheat-Sheets/SQL/mysql8.sql) · [SQL Server](../../Cheat-Sheets/SQL/sql-server.sql)

### 11 · Running balance

عايز تشوف مع كل طلب مدفوع قيمة اللي قبله في الفرع الخيالي ده، ومجموع المدفوع لحد هنا، وموقعه في ترتيب المبالغ المختلفة.

<details>
<summary>PostgreSQL</summary>

```sql
SELECT id, amount,
       LAG(amount) OVER (ORDER BY day,id) AS prior_amount,
       SUM(amount) OVER (ORDER BY day,id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS balance,
       DENSE_RANK() OVER (ORDER BY amount DESC) AS tier
FROM orders WHERE status='paid' ORDER BY day,id;
```

</details>

<details>
<summary>MySQL 8</summary>

```sql
SELECT id, amount,
       LAG(amount) OVER (ORDER BY day,id) AS prior_amount,
       SUM(amount) OVER (ORDER BY day,id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS balance,
       DENSE_RANK() OVER (ORDER BY amount DESC) AS tier
FROM orders WHERE status='paid' ORDER BY day,id;
```

</details>

<details>
<summary>SQL Server</summary>

```sql
SELECT id, amount,
       LAG(amount) OVER (ORDER BY day,id) AS prior_amount,
       SUM(amount) OVER (ORDER BY day,id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS balance,
       DENSE_RANK() OVER (ORDER BY amount DESC) AS tier
FROM #orders WHERE status='paid' ORDER BY day,id;
```

</details>

التراكمي مية وعشرين وميتين وميتين وتمانين. الرتبة واحد واتنين واتنين. السطر الحالي معناه ترتيب اليوم ورقم الطلب في أول حسابين، إنما الرتبة مبنية على المبلغ. لو حطيت رقم الطلب في ترتيب الرتبة هتفرق بين المبلغين اللي المفروض يتعادلوا.

جرب تضيف PARTITION BY customer_id في أول شباكين. هيبدأ رصيد مستقل لكل عميل. لو رتبت النتيجة النهائية باليوم زي ما هي، سطور نفس العميل مش شرط تبقى ورا بعض على الشاشة.

## اختبر نفسك · صفوف متساوية وتأثيرها على الشباك

المبالغ 50 و50 و100 بترتيب تصاعدي. لو استخدمت RANGE من أول المجموعة لحد القيمة الحالية مع ترتيب بالمبلغ فقط، إيه المجموع اللي هيظهر عند أول خمسين؟

- A. 50
- B. 0
- C. 200
- D. 100

<details>
<summary>الحل والسبب</summary>

100

الإطار هنا بيضم القيم المتعادلة في الترتيب عند النهاية. أول خمسين تشوف الخمسينين. لما ننتقل للمية هنشوف الميتين كلهم. ده فرق مهم لو متوقع كل فاتورة تزود بنفسها بس.

</details>

**تغيير في المسألة**

لو مطلوب البداية تكون خمسين وبعدها مية وبعدها ميتين، إزاي توضح نيتك؟

<details>
<summary>إيه اللي اتغير في الحل؟</summary>

اكتب ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW مع ترتيب المبلغ ورقم فريد. تحديد السطور يثبت شكل الإطار والرقم يحدد مين من المتعادلين هيشوف المجموع الأول.

</details>

## تطبيق المحاضرة على ورشة المجموعة

مين آخر دفعة للفاتورة عشرة لو رتبت باليوم بس؟ وهل RANK مناسب لو محتاج كل الحركات اللي حصلت في آخر يوم؟

<details>
<summary>افتح ورشة 05 · لو طلب واحد عليه كذا دفعة</summary>

دي ورشة مشتركة مع باقي محاضرات نفس الـQuiz. لو قريتها قبل كده استخدم نفس الحالة وحل سؤال المحاضرة دي بس.

معاك طلبات ورسايل من شركة تحصيل. كل طلب ممكن يتدفع مرة واحدة أو على كذا دفعة، وفيه طلبات لسه ماتدفعتش. مطلوب شاشة للموظف فيها كل طلب وقيمته واللي اتدفع والباقي، وقائمة تانية لأحدث دفعة لكل طلب. ابدأ من بيانات جديدة على SQLite حديثة أو PostgreSQL. استخدم مكان فاضي للتدريب. كل الجداول جوه التجربة مؤقتة.

```sql
CREATE TEMP TABLE bills(bill INT PRIMARY KEY, due INT);
CREATE TEMP TABLE parts(part INT PRIMARY KEY, bill INT, paid INT, paid_day INT);
INSERT INTO bills VALUES (7,100),(8,80),(9,50),(10,70);
INSERT INTO parts VALUES (1,7,40,1),(2,7,60,3),(3,8,80,3),
                         (4,10,20,2),(5,10,20,2);
```

قبل ما تكتب حرف SQL، اكتب جنب السبعة صفر باقي، وجنب التمانية صفر، والتسعة خمسين، والعشرة تلاتين. مجموع المستحق تلتمية، مجموع اللي وصل ميتين وعشرين، والفرق تمانين. الدفعتين الأخيرتين نفس القيمة ونفس اليوم بس كل واحدة ليها رقم مختلف. اتفقنا إن كل صف دفعة مؤكدة ومفيش مدفوعات معلقة في المثال.

### خلّي الغلط يبان الأول

```sql
SELECT COUNT(*) AS n, SUM(b.due) AS due, SUM(p.paid) AS received
FROM bills b LEFT JOIN parts p ON p.bill=b.bill;
```

هتلاقي ست سطور. السبعة ظهرت مرتين، التمانية مرة، التسعة مرة رغم غياب الدفعات، والعشرة مرتين. مجموع المستحق بقى ربعمية وسبعين. لو حاولت تصلح باستخدام DISTINCT على السعر هتنقذك الأرقام بالصدفة لأن كل فاتورة هنا مختلفة القيمة. خلى فاتورة التسعة تساوي سبعين زي العشرة، والحل ده هيكسر واحدة من الفاتورتين. مستوى الحساب اتحدد غلط قبل الجمع.

### رجع كل حاجة لمستوى الطلب

```sql
WITH totals AS (
 SELECT bill, SUM(paid) AS amount, COUNT(*) AS installments
 FROM parts GROUP BY bill
)
SELECT b.bill, b.due, COALESCE(t.amount,0) AS received,
       b.due-COALESCE(t.amount,0) AS remaining
FROM bills b LEFT JOIN totals t ON t.bill=b.bill
ORDER BY b.bill;
```

الجزء الأول رجع تلات فواتير ليهم مدفوعات. مجموع الخانات للسبعة مية والعشرة أربعين. لما ربطنا النتيجة بالجدول الأصلي التسعة مش لاقية مقابل، عوضنا الغياب بصفر لأن اتفاقنا إن ملف التحصيل كامل. لو الملف بتاع فرعها مجاش، الصفر هنا هيتحول من معلومة صحيحة لاتهام غلط إن شخص مدفعش.

لو حابب تجيب الفواتير اللي اتدفعت بأكتر من مرة، شغل الجزء الداخلي لوحده وضيف HAVING COUNT(*) أكبر من واحد بعد التجميع. لو عايز تجيب اللي لسه متدفعلوش أي حاجة، استخدم NOT EXISTS على الدفعات مع ربط رقم الفاتورة. خليك فاكر إن فاتورة عليها دفعة واحدة صغيرة مش هتظهر ضمن اللي معندهمش ولا دفعة، مع إن عندها رصيد متبقّي.

### آخر دفعة ليها ترتيب

```sql
WITH numbered AS (
 SELECT part,bill,paid,paid_day,
        ROW_NUMBER() OVER(PARTITION BY bill ORDER BY paid_day DESC,part DESC) AS rn
 FROM parts
)
SELECT bill,part,paid FROM numbered WHERE rn=1 ORDER BY bill;
```

كده اخترنا الدفعة اتنين للسبعة وتلاتة للتمانية وخمسة للعشرة. التسعة مش هتظهر هنا لأننا بدأنا من الدفعات. لو حبيت تضيف آخر دفعة جنب كل فاتورة ارجع لـbills وحط شرط rn في ON مع رقم الفاتورة. اتفقنا إن الرقم الأكبر يكسر التعادل في نفس اليوم، ولو الرقم مش بيمثل ترتيب زمني فدي قاعدة عرض وخلاص.

اختبر إضافة دفعة سادسة لفاتورة التسعة بمبلغ سبعين. المفروض الرصيد يبقى سالب عشرين، وفي تمريننا ده تنبيه إن فيه زيادة. لو حد قرر يقص كل الأرصدة السالبة لصفر في شاشة المديونية خليه يطلع الزيادة في عمود مستقل عشان متضيعش فلوس العميل.

</details>

<details>
<summary>راجع إجابة سؤال المحاضرة</summary>

عندك تعادل بين الدفعتين أربعة وخمسة. لو عايزهم هما الاتنين اكتب RANK بترتيب اليوم تنازلي جوه كل فاتورة واختار الرتبة واحد. لو عايز سطر واحد اختار قاعدة تانية لكسر التعادل مع ROW_NUMBER.

</details>

## لو دخلت على الدرس ده مباشرة

الأجزاء المقفولة دي مقتطفات من دروس مرتبطة عشان تقدر تراجع المفاهيم في نفس الملف. لو ماشي بالترتيب وفاهمها تقدر تعدّيها. كل جزء عليه رقم مصدره، وأي كود يخص السياق المذكور فيه.

<details>
<summary>مراجعة مرتبطة · 20 · Subqueries and CTEs</summary>

من [20-subqueries-and-ctes](../../Lectures/20-subqueries-and-ctes/README.md) · الأمثلة دي بتستخدم ملفات المحاضرة المرتبطة.

#### قسم المسألة لحاجتين كل واحدة ليها نتيجة

لو سألتك أنهي طلبات مدفوعة أكبر من متوسط الطلب المدفوع، هتقوللي طب استنى أحسب المتوسط الأول. بالظبط كده. ابدأ بجملة ترجع قيمة واحدة. حط فيها AVG بعد ما تصفي على المدفوع. على بياناتنا ميتين وتمانين على تلاتة، يعني تلاتة وتسعين وتلت تقريبًا. دلوقتي عندك قيمة تعرف تقارن بيها كل طلب.

```sql
SELECT id, amount
FROM orders
WHERE status = 'paid'
  AND amount > (
      SELECT AVG(CAST(amount AS DECIMAL(12,2)))
      FROM orders
      WHERE status = 'paid'
  );
```

الـQuery اللي جوه القوسين اسمها Subquery. استخدمناها هنا في مكان مستني قيمة واحدة وعمود واحد. لو شلت AVG وسبت المبالغ كلها، المحركات اللي بنتعلم عليها هترفض المقارنة بقيمة واحدة مع كذا سطر. لو عايز تسأل هل رقم معين موجود ضمن قائمة، عندك IN. لو عايز تعرف هل فيه ولو سطر واحد يحقق شرط، فكر في EXISTS.

ليه كتبنا شرط الدفع مرتين؟ الداخلية بتحدد اللي هنحسب منهم المتوسط والخارجية بتحدد اللي مسموح يطلعوا في النتيجة. ضيف على الورقة طلب ملغي بألف. لو نسيت الشرط بره ممكن يطلع مع إنه ملغي. لو نسيته جوه هيعلي المتوسط ويخفي الطلب المدفوع اللي قيمته مية وعشرين.

جرب حالة مفيش فيها مدفوع. المتوسط هيبقى NULL والمقارنة مش هتعدّي حاجة. لو محتاج سطر بيشرح إن مفيش طلبات كفاية، دي مسؤولية تانية ضيفها بوضوح في تقريرك. لما تكتر المراحل هنسمي كل خطوة باستخدام WITH عشان نعرف نراجع النتيجة اللي داخلة في الخطوة اللي بعدها.

#### ليه NOT IN ممكن تمسح النتيجة كلها؟

جرب الجملتين في أي نافذة تدريب. إنت بتسأل عن رقم سبعة في قائمة فيها تلاتة وقيمة مجهولة. أول مقارنة أكيد سبعة مختلف عن تلاتة. تاني مقارنة معرفناش القيمة المجهولة يمكن تكون سبعة. عشان تستنتج إنه مش في القائمة لازم تبقى واثق إنه مختلف عن كل عنصر. النتيجة مش محسومة وشرط WHERE مش هيعدي السطر.

```sql
SELECT 7 AS wanted WHERE 7 NOT IN (3, NULL);
WITH blocked AS (SELECT 3 AS k UNION ALL SELECT NULL)
SELECT 7 AS wanted WHERE NOT EXISTS (
  SELECT 1 FROM blocked WHERE blocked.k=7
);
```

السؤال التاني بيدور هل فيه سطر مطابق بشكل مؤكد. محدش حقق المساواة فـNOT EXISTS اتحققت. راجع أنهي سؤال يناسب المطلوب فعلًا. لو المفتاح اللي عندك نفسه ناقص، عدم وجود تطابق مش معناه إنك تأكدت من هوية الشخص. راجع السجل الناقص لوحده قبل أي قرار عليه.

</details>

<details>
<summary>مراجعة مرتبطة · 18 · Grouping and Having</summary>

من [18-grouping-and-having](../../Lectures/18-grouping-and-having/README.md) · الأمثلة دي بتستخدم ملفات المحاضرة المرتبطة.

#### افرد الطلبات على المكتب وبعدين لمها في مجموعات

العميل الأول عنده الطلبات 101 و103 و105. العميل التاني عنده 102. التالت عنده 104. ارسم دايرة حوالين كل عميل، وبعدها شيل أي طلب مش مدفوع من كل دايرة. هتلاقي الدايرة التالتة فضيت تمامًا. لو جمعت المدفوع من جدول الطلبات بعد الفلترة، العميل التالت مش هيظهر من الأساس. وجوده برقم صفر هيحتاج تصميم مختلف.

```sql
SELECT customer_id, COUNT(*) AS paid_orders,
       SUM(amount) AS spent
FROM orders
WHERE status = 'paid'
GROUP BY customer_id
HAVING SUM(amount) >= 100
ORDER BY spent DESC, customer_id;
```

بعد فلترة السطور عندنا 101 و102 و105. GROUP BY بتلم اللي ليهم نفس رقم العميل في مجموعة واحدة. أول مجموعة فيها اتنين بمجموع ميتين، وتاني مجموعة فيها واحد بتمانين. HAVING بتبص على النتيجة بتاعة كل مجموعة فهتستبعد التانية. دلوقتي بقى عندنا سطر واحد للعميل الأول ومعاه اتنين وميتين.

إيه اللي هيحصل لو بدل شرط HAVING حطينا شرط amount أكبر من أو يساوي مية جوه WHERE؟ هيفضل الطلب 101 لوحده. العميل نفسه طلع في الحالتين، لكن بدل ما يبان إنه دفع ميتين في مرتين، هيبان إنه دفع مية وعشرين مرة واحدة. لو بتختبر الكود بمجرد إنك تراجع أسماء العملاء الاختبار هيفوت المشكلة.

جرب تضيف day في GROUP BY مع customer_id. أول مجموعة للعميل الأول هتتفصل ليومين. لو حافظت على نفس شرط المية هتشوف المية وعشرين وتختفي التمانين. ده ليه مينفعش تضيف يوم الطلب في النتيجة عشان شكله حلو وخلاص. اتفق الأول السطر النهائي هيحكي عن عميل ولا عميل في يوم.

#### التجميع على مستويين

```sql
WITH day_totals AS (
  SELECT day, SUM(amount) AS cash
  FROM orders WHERE status='paid'
  GROUP BY day
)
SELECT COUNT(*) AS days_with_sales, AVG(1.0*cash) AS avg_day
FROM day_totals;
```

هنتعلم WITH بالتفصيل بعد محاضرتين. مؤقتًا اعتبر إنك كتبت نتيجة أول سؤال على ورقة اسمها day_totals. الورقة فيها أول يناير ميتين وتالت يناير تمانين. النتيجة التانية متوسط اليومين اللي حصل فيهم مبيعات مدفوعة، مية وأربعين. سؤال هل ده متوسط أول تلات أيام من يناير؟ لأ، يوم اتنين مش ظاهر أصلًا.

لو عايز متوسط التلات أيام وعارف إن بياناتهم مكتملة، جهز قائمة التلات تواريخ واربط الملخص بيها وحط صفر عند غياب مبيعات اليوم المؤكد. هتقسم ميتين وتمانين على تلاتة. لاحظ إن ده اتفق بالصدفة مع متوسط الطلب المدفوع لأن عدد الطلبات تلاتة برضه. ضيف طلب صغير في أول يوم وشوف المقامين هيفترقوا إزاي.

</details>

<details>
<summary>مراجعة مرتبطة · 17 · Nulls and Aggregation</summary>

من [17-nulls-and-aggregation](../../Lectures/17-nulls-and-aggregation/README.md) · الأمثلة دي بتستخدم ملفات المحاضرة المرتبطة.

#### احسب بآلة حاسبة قبل ما تستخدم AVG

لو عندك تلات موظفين قبضوا مية وصفر ولسه التالت كشفه موصلش، كام واحد عندك؟ تلاتة. كام مرتب معروف؟ اتنين. متوسط اللي نعرفه خمسين. لو حسبت التالت بصفر هتلاقي المتوسط تلاتة وتلاتين وتلت. مديرك ممكن يكون محتاج واحد من الاتنين لكن لازم تقول سميت الرقم إيه. في SQL فيه قيمة مخصوصة لغياب المعلومة اسمها NULL.

```sql
SELECT COUNT(*) AS rows_seen,
       COUNT(amount) AS known,
       COUNT(*) - COUNT(amount) AS missing,
       MIN(amount) AS low, MAX(amount) AS high,
       AVG(CAST(amount AS DECIMAL(12,2))) AS avg_known
FROM orders;
```

على الخمس طلبات عندنا هتشوف خمسة وأربعة وواحد وأربعين ومية وعشرين وتمانين بالترتيب. الـCAST بيحول القيمة لنوع محدد قبل الحساب، واخترنا نوع عشري عشان متوسط أعداد صحيحة ممكن يبقى فيه كسر. لو دخلت مجموعة جديدة مجموعها خمسة وعددها اتنين، متضمنش إن كل محرك هيرجع الكسر بنفس الطريقة مع نوع صحيح. حول قبل ما تضيع الدقة.

لما تكتب شرط زي المبلغ أكبر من خمسين والمبلغ نفسه ناقص، إنت متعرفش الشرط اتحقق ولا لأ. SQL بتميّز الحالة دي باسم UNKNOWN. الـWHERE بتعدّي اللي متأكدين إنه TRUE بس. عشان كده شرط أكبر من خمسين والعكس أصغر من أو يساوي خمسين لو جمعت نتايجهم مش لازم يغطوا الجدول كله. فاضل اللي قيمته مش معروفة.

لو مطلوب تعرف رقم الطلب اللي مبلغُه ناقص اكتب WHERE amount IS NULL. لو محتاج تستبدل الناقص برقم للعرض بس، خلّي القيمة الأصلية جنب الجديدة عشان اللي بيستخدم النتيجة يعرف الفرق. تحويل الغياب لصفر من أول خطوة بيخلي السؤال عن عدد القيم اللي كانت ناقصة أصعب بكتير.

#### اكتب نتيجة مفهومة حتى لو المجموعة فاضية

```sql
SELECT COUNT(*) AS n,
       COUNT(amount) AS known,
       SUM(amount) AS subtotal,
       CASE WHEN COUNT(*)=0 THEN 'empty'
            WHEN COUNT(*)=COUNT(amount) THEN 'complete'
            ELSE 'partial' END AS quality
FROM orders WHERE status='paid';
```

بتجمع من غير GROUP BY فعندك صف نتيجة واحد حتى لو مفيش طلبات. على الملف الحالي هتشوف تلاتة وتلاتة وميتين وتمانين وحالة complete. غيّر المدفوع لـpending. عندك واحد وصفر ومجموع مجهول والحالة partial. غيّره لقيمة مش موجودة هتلاقي صفر وصفر ومجموع مجهول لكن الحالة empty.

ليه قدمنا اختبار الصفر على اختبار تساوي العدّادين؟ الاتنين بيساووا بعض لما مفيش حاجة، ولو عملتها بالعكس هتلاقي تقرير فاضي مكتوب عليه كامل. الأرقام الحسابية وحدها ممكن متقولش كل الحكاية. حط جنبها الحالة اللي تخلي اللي بيقراها يعرف يتخذ قرار. وخلي بالك الفحص ده خاص باكتمال خانة المبلغ وسط اللي وصل، مش بيكشف لو ملف فرع كامل مجاش.

</details>

<details>
<summary>مراجعة مرتبطة · 19 · Joins and Fanout</summary>

من [19-joins-and-fanout](../../Lectures/19-joins-and-fanout/README.md) · الأمثلة دي بتستخدم ملفات المحاضرة المرتبطة.

#### قبل ما توصل جدولين اعرف عدد السطور اللي مستنيها

افتح ملف العملاء جنب الطلبات. في الأول رقم العميل واسمه هنا متوفر كرقم بس ومعاه المدينة. في التاني كل طلب عنده عمود اسمه customer_id. إنت عايز تطبع رقم الطلب وبجانبه مدينة العميل. لو عملتها بإيدك هتمسك أول طلب وتشوف رقمه في عمود العميل وتروح تدور في جدول العملاء على الرقم ده. جملة JOIN بتوصف العلاقة دي للمحرك.

```sql
SELECT o.id AS order_id, o.customer_id, c.city
FROM orders AS o
JOIN customers AS c ON c.id = o.customer_id
ORDER BY o.id;
```

الحرف o اختصار مؤقت للطلبات والحرف c للعملاء. لما الاتنين عندهم عمود اسمه id لازم تحدد إنت تقصد أنهي واحد. الجزء قبل النقطة هو الجدول وبعدها اسم العمود. شرط ON بيقول إمتى سطر من دول وسطر من دول ينفع يبقوا جنب بعض. أول طلب رقمه 101 وعميله 1، يبقى المدينة Cairo. الطلب 102 هتلاقيه مرتبط بالجيزة.

في المثال ده كل طلب له عميل موجود والرقم فريد عند العملاء. مستني خمس سطور. لو لقيت ستة اسأل هل فيه رقم عميل مكرر ولا إنت وصلت باستخدام خانة غير مميزة. جرب تتخيل إننا ربطنا جدولين بالمدينة بدل العميل. القاهرة لوحدها عندنا فيها عميلين، فمعلومة المدينة مش كفاية تعرف منها الشخص اللي اشترى.

لو بدلت طرفي الـJOIN العادي وفضلت محافظ على نفس شرط المساواة ونفس الأعمدة والترتيب، هتلاقي نفس الأزواج. مع LEFT JOIN طرف البداية مهم عشان هو اللي السطور بتاعته هتفضل موجودة لو مفيش تطابق. حاول تتوقع الفرق على عميل السويس قبل ما تبص على التجربة اللي جاية.

#### إزاي تختبر الربط حتى لو الإيراد شكله مضبوط؟

قبل الربط سجل عدد الطلبات المختلفة، وبعد الربط عد التكرار لكل رقم طلب. لو المفروض كل طلب يجيب مدينة واحدة فالأرقام اللي عددها أكبر من واحد لازم تتراجع. لو الهدف طلب مع كل منتج فيه فالتكرار ممكن يبقى متوقع، والاختبار الصح يكون على رقم الطلب ورقم البند مع بعض.

```sql
SELECT o.id,COUNT(c.id) AS matches
FROM orders o LEFT JOIN customers c ON c.id = o.customer_id
GROUP BY o.id
HAVING COUNT(c.id) <> 1;
```

على الملف الحالي متوقع مفيش نتائج. لو شلت عميل من نسخة مرجعية للقراءة بعيد عن الجدول الأصلي واشتغلت على النسخة، هتلاقي طلباته ظهرت بعدد صفر. لو جمعنا بعد INNER JOIN بس مش هنشوف الطلبات المفقودة أساسًا. استخدام LEFT هنا مع عد مفتاح الناحية التانية بيخليك تمسك الحالتين. بنفترض إن المفتاح في الطلبات فريد وإلا محتاج تصحح النقطة دي الأول.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 05](../../Quizzes/05.md) · [Module assignment · 03](../../Assignments/03.md)

[← 20](../../Lectures/20-subqueries-and-ctes/README.md) · [All sessions](../../README.md) · [22 →](../../Lectures/22-transactions-and-isolation/README.md)
