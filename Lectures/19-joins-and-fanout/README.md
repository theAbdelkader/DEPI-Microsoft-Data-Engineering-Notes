# 19 · Joins and Fanout

SQL and Database Management　/　[← 18](../../Lectures/18-grouping-and-having/README.md) · [All sessions](../../README.md) · [20 →](../../Lectures/20-subqueries-and-ctes/README.md)

## إزاي LEFT JOIN يخفي عميل مع إنه المفروض يحافظ عليه؟

INNER بياخد المتطابق، LEFT بيحافظ على اليسار، RIGHT العكس وFULL بيحافظ على الناحيتين لو المحرك بيدعمه. شرط على اليمين في WHERE ممكن يستبعد الـRows اللي قيمتها NULL بعد الربط.

## Build the join one row at a time

بص على الطلبات من ناحية خدمة العملاء. أنا محتاج أطلع قائمة بكل العملاء وأكتب جنب كل واحد المدفوع. قبل ما أفتح الـEditor هكتب الأربع أسماء أو الـIDs اللي لازم يكونوا موجودين في الآخر. الخطوة دي لوحدها هتجاوب على سؤال مهم. أبدأ من customers ولا orders؟ لو بدأت من الطلبات بس، فين عميل السويس اللي لسه مسجل معملش حاجة؟

خلينا نقف عند كلمة JOIN ثواني. كل Row من الناحية الأولى بدوّر لها على كل الـRows اللي شرط ON بيتحقق معاها في الناحية التانية. ده وصف للنتيجة اللي المفروض أحصل عليها، مش شرط يكون الطريقة الحرفية اللي الـEngine هينفذ بيها. بالنسبة للعميل 1، لو الشرط مساواة الـID فقط، هجيب 101 و103 و105. لو كمان طلبت إن الحالة تبقى paid هجيب 101 و105. لما يطلع صفين لعميل واحد ده طبيعي جدًا لأن السؤال لسه على مستوى الطلب.

### Compare three queries that look almost identical

نفّذ التلاتة بعد إنشاء الـTables. هنا هعرض الأعمدة الخام قبل أي SUM عشان نشوف الصف اللي اختفى بالظبط.

```sql
-- A
SELECT c.id, o.id AS order_id
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
WHERE o.status = 'paid'
ORDER BY c.id, o.id;

-- B
SELECT c.id, o.id AS order_id
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
WHERE o.status = 'paid' OR o.id IS NULL
ORDER BY c.id, o.id;

-- C
SELECT c.id, o.id AS order_id
FROM customers c
LEFT JOIN orders o
  ON o.customer_id = c.id AND o.status = 'paid'
ORDER BY c.id, o.id;
```

| Customer | All matches before filtering | A | B | C |
|---|---|---|---|---|
| 1 | 101, 103, 105 | 101, 105 | 101, 105 | 101, 105 |
| 2 | 102 | 102 | 102 | 102 |
| 3 | 104 pending | absent | absent | NULL |
| 4 | None | absent | NULL | NULL |

ركز على 3 و4. العميل 4 ملوش Match من أول لحظة، عشان كده LEFT JOIN عمله Row فيها قيم اليمين فاضية. في B الشرط التاني سمح للـRow دي تعدي. طب العميل 3؟ عنده 104. لحظة الربط الـEngine لقى تطابق حقيقي، وبعدها الفلتر شاله. مفيش خطوة بترجع تدور على الناس اللي اتمسحت وتعملهم Row بديلة.

في C أنا قلت إن الـMatch من البداية لازم يكون طلب مدفوع. ساعتها 104 مش مرشح أصلًا، فالعميل 3 هيتعامل معاملة 4. خليك فاكر إن كلمة absent في الجدول معناها مفيش Row، وكلمة NULL معناها الـRow موجودة بس الـOrder ID ناقص. الفرق ده هو أساس العد الصح.

### A real invoice with two one-to-many relationships

تخيل إن الفاتورة فيها بندين واحد بـ50 والتاني بـ50، والعميل دفع 70 كارت و30 كاش. لو حد ادّاك Table للبنود وTable للمدفوعات وقالك «اربطهم على رقم الطلب»، كل بند هيتربط بكل دفعة. شوف الArray الصغيرة دي قبل ما تكتب أي كود.

| Line | Price | Payment | Received |
|---|---:|---|---:|
| A | 50 | Card | 70 |
| A | 50 | Cash | 30 |
| B | 50 | Card | 70 |
| B | 50 | Cash | 30 |

لو جمعت Price وReceived هتلاقي الاتنين 200، ولو بتراجع إن «المباع يساوي المحصل» بس هتعدّي الخطأ. المساواة هنا فضلت صحيحة لأن الطرفين اتضاعفوا بنفس النسبة. عشان تختبر قيمة المقارنة نفسها لازم ترجع لمجموع مستقل من كل مصدر قبل الربط.

هنا ناس كتير بتجرب DISTINCT. على الـReceived هيقول 70 زائد 30 ويفرح إن المشكلة اتحلت. على الـPrice هيقول 50 بس لأن البندين ليهم نفس القيمة. انت محتاج تميّز بند عن بند بمعرّف البند، مش بالمبلغ. في آخر الـWorkshop هتلاقي الـQueries اللي بتطلع النتيجتين الغلط وبعدها الحل.

### What if the business wants payment per item?

ممكن حد يطلب يعرف كل بند اتدفع منه كام كاش وكام كارت. حتى لو الـJoin اتصلح والإجمالي بقى 100، المعلومات اللي عندي مش بتربط كل دفعة ببند. ممكن أوزع نسبيًا 35 كارت و15 كاش لكل بند، بس ده افتراض محاسبي لازم يتسمى بوضوح. لو محتاج الواقع الفعلي، دور على Table فيها توزيع المدفوعات على البنود. ساعات أقوى إجابة كمهندس إنك تشرح إيه اللي الـData تقدر تثبته وإيه اللي محتاج مصدر تاني.

## Count matches before summing

ابدأ بجدولين على ورقة. العملاء 1 و2 و3 و4. الطلبات المدفوعة 101 للعميل 1 و102 للعميل 2 و105 للعميل 1. لما أقول ON c.id=o.customer_id أنا بحدد إيه اللي يخلي صفين ينفع يركبوا على بعض. مش بقول اختار أول Match وخلاص.

الـINNER JOIN هيطلع 3 Rows. الـLEFT JOIN من العملاء هيطلع 5، اتنين للعميل 1 وواحد للعميل 2 وصف بقيم NULL ناحية الطلب لكل واحد من 3 و4. لو كتبت COUNT(*) جوه مجموعة العميل 4 هيطلع 1. لكن COUNT(o.id) هيطلع صفر لإن مفيش Order ID فعلي.

ليه نقل paid للـWHERE بيبوّظ النتيجة؟ العميل 3 عنده Match لطلب pending فمش هياخد صف NULL بديل. بعدين الـWHERE هتمسح الـpending. حتى حيلة OR o.id IS NULL هتنقذ 4 بس وهتضيّع 3. الحل أحط تعريف الطلب المطلوب جوه ON من الأول.

### Worked example

اربط العملاء بالطلبات وخلي status='paid' جوه ON. عميل 4 من السويس معندوش طلبات، وعميل 3 طلبه معلّق. الاتنين لازم يظهروا بصفر. عدّ o.id عشان الصف اللي من غير طلب مايتحسبش.

```mermaid
flowchart TD
    A[Order 101] --> B[3 lines]
    A --> C[2 payments]
    B --> D[Sum by order]
    C --> E[Sum by order]
    D --> F[Join at order grain]
    E --> F
```

### Lab files

[mysql8.sql](mysql8.sql) · [postgresql.sql](postgresql.sql) · [sql-server.sql](sql-server.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الـTables مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
SELECT c.id, COUNT(o.id) AS n, COALESCE(SUM(o.amount),0) AS revenue
FROM customers c
LEFT JOIN orders o ON c.id=o.customer_id AND o.status='paid'
GROUP BY c.id ORDER BY c.id;
```

الناتج المتوقع بنفس ترتيب الـColumns في نسخة PostgreSQL

```text
(1, 2, 200)
(2, 1, 80)
(3, 0, 0)
(4, 0, 0)
```

### Query walkthrough

الـQueries دي بالنتايج على نفس الـFixture. افتح [workshop.sql](workshop.sql) وشغّله لوحده في اتصال PostgreSQL جديد. جرب تتوقع عدد الـRows قبل كل خطوة.

#### Inner join

```sql
SELECT c.id AS customer,o.id AS order_id FROM customers c
INNER JOIN orders o ON o.customer_id=c.id AND o.status='paid'
ORDER BY c.id,o.id;
```

| customer | order_id |
|---|---|
| 1 | 101 |
| 1 | 105 |
| 2 | 102 |

عميل 3 و4 ملهمش Match مدفوع.

#### Left join

```sql
SELECT c.id AS customer,o.id AS order_id FROM customers c
LEFT JOIN orders o ON o.customer_id=c.id AND o.status='paid'
ORDER BY c.id,o.id;
```

| customer | order_id |
|---|---|
| 1 | 101 |
| 1 | 105 |
| 2 | 102 |
| 3 | NULL |
| 4 | NULL |

خلي بالك من صفوف NULL في الآخر.

#### Right join

```sql
SELECT c.id AS customer,o.id AS order_id FROM orders o
RIGHT JOIN customers c ON o.customer_id=c.id AND o.status='paid'
ORDER BY c.id,o.id;
```

| customer | order_id |
|---|---|
| 1 | 101 |
| 1 | 105 |
| 2 | 102 |
| 3 | NULL |
| 4 | NULL |

بدلنا ترتيب الناحيتين وحافظنا على العملاء. دي نفس النتيجة.

#### Full outer join

```sql
WITH source_a AS (SELECT id FROM orders WHERE id<=103),
source_b AS (SELECT id FROM orders WHERE id>=103)
SELECT a.id AS id_a,b.id AS id_b FROM source_a a
FULL OUTER JOIN source_b b ON a.id=b.id ORDER BY COALESCE(a.id,b.id);
```

| id_a | id_b |
|---|---|
| 101 | NULL |
| 102 | NULL |
| 103 | 103 |
| NULL | 104 |
| NULL | 105 |

103 مشترك. أي NULL بيكشف نقص في مصدر. MySQL 8 معندوش FULL OUTER JOIN مباشر.

#### Cross join

```sql
SELECT c.id, s.kind FROM customers c CROSS JOIN
(SELECT 'email' AS kind UNION ALL SELECT 'sms') s ORDER BY c.id,s.kind;
```

| id | kind |
|---|---|
| 1 | email |
| 1 | sms |
| 2 | email |
| 2 | sms |
| 3 | email |
| 3 | sms |
| 4 | email |
| 4 | sms |

كل عميل مع كل قناة، 4 ضرب 2. لو مليون عميل راجع الحجم قبل التشغيل.

#### Self join

```sql
SELECT a.id AS first_id,b.id AS second_id FROM orders a
JOIN orders b ON a.customer_id=b.customer_id AND a.id<b.id
ORDER BY a.id,b.id;
```

| first_id | second_id |
|---|---|
| 101 | 103 |
| 101 | 105 |
| 103 | 105 |

نفس الـTable بدورين. علامة أصغر من منعت ربط الطلب بنفسه ومنعت تكرار الزوج بالعكس.

#### Fanout

```sql
WITH items AS (SELECT 101 AS oid,50 AS price UNION ALL SELECT 101,50),
pays AS (SELECT 101 AS oid,70 AS paid UNION ALL SELECT 101,30)
SELECT COUNT(*) AS joined_rows,SUM(price) AS wrong_sales,
 SUM(DISTINCT price) AS also_wrong, SUM(paid) AS wrong_payments
FROM items JOIN pays USING(oid);
```

| joined_rows | wrong_sales | also_wrong | wrong_payments |
|---|---|---|---|
| 4 | 200 | 50 | 200 |

الحقيقي 100 لكل ناحية. DISTINCT شالت سطر بيع حقيقي.

#### Aggregate first

```sql
WITH items AS (SELECT 101 AS oid,50 AS price UNION ALL SELECT 101,50),
pays AS (SELECT 101 AS oid,70 AS paid UNION ALL SELECT 101,30),
a AS (SELECT oid,SUM(price) AS sales FROM items GROUP BY oid),
b AS (SELECT oid,SUM(paid) AS payments FROM pays GROUP BY oid)
SELECT oid,sales,payments FROM a JOIN b USING(oid);
```

| oid | sales | payments |
|---|---|---|
| 101 | 100 | 100 |

الـJoin دلوقتي واحد لواحد. اختبر طلب ملوش دفعات وقرر هل محتاج LEFT.

### Try it yourself

اعرض عدد المدفوع وإجماليه لكل عميل حتى لو صفر.

<details>
<summary>Show walkthrough</summary>

ابدأ بالعملاء واعمل LEFT JOIN بشرط الدفع في ON ثم COUNT(o.id) وCOALESCE(SUM(o.amount),0). النتائج بالترتيب (2,200)، (1,80)، (0,0)، (0,0).

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 05](../../Quizzes/05.md) · [Module assignment · 03](../../Assignments/03.md)

[← 18](../../Lectures/18-grouping-and-having/README.md) · [All sessions](../../README.md) · [20 →](../../Lectures/20-subqueries-and-ctes/README.md)
