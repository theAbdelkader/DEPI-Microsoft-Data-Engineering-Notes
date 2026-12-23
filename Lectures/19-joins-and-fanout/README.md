# 19 · Joins and Fanout

SQL and Database Management　/　[← 18](../../Lectures/18-grouping-and-having/README.md) · [All sessions](../../README.md) · [20 →](../../Lectures/20-subqueries-and-ctes/README.md)

> أمثلة orders وcustomers في أول المحاضرة على جداول التدريب بتاعة PostgreSQL. افتح postgresql.sql من نفس الفولدر في اتصال تدريب جديد ونفّذ جزء إنشاء الجداول والصفوف الأول. معمل SQLite في آخر الدرس مستقل.

## قبل ما توصل جدولين اعرف عدد السطور اللي مستنيها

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

## إزاي تختبر الربط حتى لو الإيراد شكله مضبوط؟

قبل الربط سجل عدد الطلبات المختلفة، وبعد الربط عد التكرار لكل رقم طلب. لو المفروض كل طلب يجيب مدينة واحدة فالأرقام اللي عددها أكبر من واحد لازم تتراجع. لو الهدف طلب مع كل منتج فيه فالتكرار ممكن يبقى متوقع، والاختبار الصح يكون على رقم الطلب ورقم البند مع بعض.

```sql
SELECT o.id,COUNT(c.id) AS matches
FROM orders o LEFT JOIN customers c ON c.id = o.customer_id
GROUP BY o.id
HAVING COUNT(c.id) <> 1;
```

على الملف الحالي متوقع مفيش نتائج. لو شلت عميل من نسخة مرجعية للقراءة بعيد عن الجدول الأصلي واشتغلت على النسخة، هتلاقي طلباته ظهرت بعدد صفر. لو جمعنا بعد INNER JOIN بس مش هنشوف الطلبات المفقودة أساسًا. استخدام LEFT هنا مع عد مفتاح الناحية التانية بيخليك تمسك الحالتين. بنفترض إن المفتاح في الطلبات فريد وإلا محتاج تصحح النقطة دي الأول.

## معمل الدوال والأوامر

الأمثلة الجاية معمل مستقل بـSQLite. كل مثال بيبدأ ببيانات التدريب من الأول. تقدر تشغلهم من جذر المشروع بـ`python tools/functions.py 19`. لو بتراجع محرك تاني استخدم ملفات المحاضرة الأصلية فوق، لأن أنواع الأعمدة وأوامر التاريخ والخطط بتختلف.

### INNER JOIN

كل تطابق بيطلع سطر. مفيش حاجة في المثال ده تمنع ظهور نفس المدينة كذا مرة.

```sql
SELECT o.id,c.city FROM orders o INNER JOIN customers c ON c.id=o.customer_id ORDER BY o.id;
```

<details>
<summary>افتح الناتج بعد ما تجرّب</summary>

```text
id | city
101 | Cairo
102 | Giza
103 | Cairo
104 | Cairo
105 | Cairo
```

لما تطلب بيانات عميل واحد راجع تفرد المفتاح عنده.

</details>

### LEFT JOIN

احتفظنا بكل عميل وعدينا اللي ليه رقم طلب مطابق.

```sql
SELECT c.id,COUNT(o.id) AS n FROM customers c LEFT JOIN orders o ON c.id=o.customer_id AND o.status='paid' GROUP BY c.id ORDER BY c.id;
```

<details>
<summary>افتح الناتج بعد ما تجرّب</summary>

```text
id | n
1 | 2
2 | 1
3 | 0
4 | 0
```

لو استعملت COUNT(*) عميل السويس هيطلع واحد بدل صفر.

</details>

### CROSS JOIN

كل عميل مع كل طلب، أربعة في خمسة بعشرين.

```sql
SELECT COUNT(*) AS pairs FROM customers CROSS JOIN orders;
```

<details>
<summary>افتح الناتج بعد ما تجرّب</summary>

```text
pairs
20
```

مفيد لبناء شبكة احتمالات، مش لمعرفة مين فعلا اشترى.

</details>

### Self join

بنقارن سطرين في نفس الجدول حسب العميل واليوم.

```sql
SELECT a.id AS older,b.id AS newer FROM orders a JOIN orders b ON a.customer_id=b.customer_id AND a.day<b.day ORDER BY a.id,b.id;
```

<details>
<summary>افتح الناتج بعد ما تجرّب</summary>

```text
older | newer
101 | 103
101 | 105
103 | 105
```

شرط أصغر هنا بيستبعد أي طلبين يومهم واحد حتى لو بينهم ساعات.

</details>

### Anti join

اختار اللي ملوش أي طلب بالنظر لمفتاح مضمون الوجود في حالة التطابق.

```sql
SELECT c.id FROM customers c LEFT JOIN orders o ON c.id=o.customer_id WHERE o.id IS NULL;
```

<details>
<summary>افتح الناتج بعد ما تجرّب</summary>

```text
id
4
```

فحص المبلغ بدل المفتاح هيضم العميل صاحب الطلب المعلق بالغلط.

</details>

## قارن نفس السؤال على تلات محركات

افتح ملف محرك واحد في اتصال تدريب جديد. السكريبت بيجهز الجداول المؤقتة في أوله وبيشغل كل الأسئلة مرقمة، فلو عايز تحل بنفسك نفّذ لحد نهاية INSERT بس. خليك في نفس الاتصال. في MySQL استخدمنا قوائم ثابتة في السؤال التاسع وWindow Function في العاشر عشان ما نفتحش نفس الـTemporary Table مرتين في Query واحدة. صيغة SQL Server هنا بتفترض إصدار بيدعم TRIM زي 2017 أو أحدث.

[PostgreSQL](../../Cheat-Sheets/SQL/postgresql.sql) · [MySQL 8](../../Cheat-Sheets/SQL/mysql8.sql) · [SQL Server](../../Cheat-Sheets/SQL/sql-server.sql)

### 08 · Keep every customer

المطلوب كل العملاء حتى اللي ملهوش طلب أو طلبه لسه معلق. اعرض آخر يوم إنشاء لطلب مدفوع وعدد الطلبات المدفوعة.

<details>
<summary>PostgreSQL</summary>

```sql
SELECT c.id, c.city, MAX(o.day) AS last_paid_order_day,
       COUNT(o.id) AS n
FROM customers c LEFT JOIN orders o
  ON c.id=o.customer_id AND o.status='paid'
GROUP BY c.id,c.city ORDER BY c.id;
```

</details>

<details>
<summary>MySQL 8</summary>

```sql
SELECT c.id, c.city, MAX(o.day) AS last_paid_order_day,
       COUNT(o.id) AS n
FROM customers c LEFT JOIN orders o
  ON c.id=o.customer_id AND o.status='paid'
GROUP BY c.id,c.city ORDER BY c.id;
```

</details>

<details>
<summary>SQL Server</summary>

```sql
SELECT c.id, c.city, MAX(o.day) AS last_paid_order_day,
       COUNT(o.id) AS n
FROM #customers c LEFT JOIN #orders o
  ON c.id=o.customer_id AND o.status='paid'
GROUP BY c.id,c.city ORDER BY c.id;
```

</details>

هتشوف أربع عملاء. يوم تلاتة يناير للأول وواحد يناير للتاني، والباقي مفيش تاريخ مدفوع معروف. استخدام MAX على نص هنا ينفع عشان شكل اليوم ثابت وفرز النص متوافق مع التاريخ. متسمّيش الخانة يوم التحصيل لأننا معندناش اليوم ده أصلًا.

لو عايز تعرض العميل اللي معندوش أي طلب حتى لو مش مدفوع استخدم NOT EXISTS على كل طلباته. صيغة السؤال بتفرق بين واحد لسه مستني الدفع وواحد لسه مشترش.

### 09 · Full comparison

فريقين سلموك قوايم طلبات. الأولى أرقام أصغر من أو تساوي 103، والتانية من 103 لفوق. عايز الصفوف المشتركة والفروق من غير ما تضيع حالة من الناحية التانية.

<details>
<summary>PostgreSQL</summary>

```sql
WITH left_list AS (SELECT id FROM orders WHERE id<=103),
     right_list AS (SELECT id FROM orders WHERE id>=103)
SELECT a.id AS id_left,b.id AS id_right FROM left_list a FULL OUTER JOIN right_list b ON a.id=b.id ORDER BY COALESCE(a.id,b.id);
```

</details>

<details>
<summary>MySQL 8</summary>

```sql
-- Independent sample lists for this MySQL example
WITH left_list AS (SELECT 101 AS id UNION ALL SELECT 102 UNION ALL SELECT 103),
     right_list AS (SELECT 103 AS id UNION ALL SELECT 104 UNION ALL SELECT 105)
SELECT a.id AS id_left,b.id AS id_right FROM left_list a LEFT JOIN right_list b ON a.id=b.id
UNION ALL
SELECT a.id,b.id FROM right_list b LEFT JOIN left_list a ON a.id=b.id WHERE a.id IS NULL;
```

</details>

<details>
<summary>SQL Server</summary>

```sql
WITH left_list AS (SELECT id FROM #orders WHERE id<=103),
     right_list AS (SELECT id FROM #orders WHERE id>=103)
SELECT a.id AS id_left,b.id AS id_right FROM left_list a FULL OUTER JOIN right_list b ON a.id=b.id ORDER BY COALESCE(a.id,b.id);
```

</details>

هتشوف 101 و102 في الأولى بس، و103 مشترك، و104 و105 في التانية بس. صيغة MySQL هنا بتجمع ربط خارجي من ناحية مع السطور غير المطابقة من الناحية التانية. لاحظ استخدام UNION ALL لأننا بنعالج التداخل بشرط واضح مش بافتراض إن أي سطرين متشابهين لازم يتمسحوا.

لو المفتاح ممكن يتكرر في كل ناحية، وجود مشترك مش كفاية. عد مرات ظهور كل مفتاح الأول وقرر هل مطلوب مقارنة عدد التكرارات ولا كل أزواج التطابق.

## اختبر نفسك · حاصل ضرب العلاقات

طلب واحد ليه تلات بنود ودفعتين ورسم شحن سبعة. وصلت الطلب بالبُنود والدفعات على رقم الطلب في نفس الوقت. SUM لرسم الشحن بعد الربط هتطلع كام؟

- A. 42
- B. 21
- C. 14
- D. 7

<details>
<summary>الحل والسبب</summary>

42

كل بند قابل الدفعتين فطلع ست سطور. رسم الشحن موجود على مستوى الطلب فاتكرر ست مرات. لو جمعت قيمة كل دفعة هتتكرر تلات مرات، وقيمة كل بند هتتكرر مرتين. كل عمود اتضاعف بمعامل مختلف حسب مستواه.

</details>

**تغيير في المسألة**

ينفع نقسم كل المجاميع على ستة وخلاص؟

<details>
<summary>إيه اللي اتغير في الحل؟</summary>

مش هينفع لأن عدد البنود والدفعات بيتغير من طلب للتاني ومعامل تكرار كل مقياس مختلف. اعمل ملخص مستقل للبنود وملخص للدفعات وارجع للطلبات. اختبر طلب تاني ملوش دفعات عشان متخسروش.

</details>

## تطبيق المحاضرة على ورشة المجموعة

لو مطلوب عرض كل الفواتير حتى اللي محدش دفع فيها، حط شرط إن الدفعة في اليوم التالت من غير ما تخسر الفواتير التانية.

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

حط شرط اليوم مع شرط الفاتورة في ON. هتلاقي سبعة ليها ستين وتمانية ليها تمانين وتسعة وعشرة مفيش ليهم دفعة مطابقة في اليوم ده. ده مختلف عن قول إن تسعة وعشرة الاتنين مفيش عليهم أي دفع على الإطلاق.

</details>

## لو دخلت على الدرس ده مباشرة

الأجزاء المقفولة دي مقتطفات من دروس مرتبطة عشان تقدر تراجع المفاهيم في نفس الملف. لو ماشي بالترتيب وفاهمها تقدر تعدّيها. كل جزء عليه رقم مصدره، وأي كود يخص السياق المذكور فيه.

<details>
<summary>مراجعة مرتبطة · 14 · Relational Design</summary>

من [14-relational-design](../../Lectures/14-relational-design/README.md) · الأمثلة دي بتستخدم ملفات المحاضرة المرتبطة.

#### صمم على الورقة قبل ما تفتح الـDatabase

خد فاتورة سوبر ماركت، واقسمها بعينك لحاجات بتتكتب مرة فوق زي رقم الفاتورة وتاريخها، وحاجات بتتكرر سطر تحت سطر زي اسم الصنف والكمية. دلوقتي عندك طريقة تفكر في الـTables. أي حاجة محتاج تفتكر عنها معلومات لوحدها زي عميل أو منتج هنعتبرها Entity. العلاقات بتمثل الحاجات اللي بتربطهم. جرب تقول الجملة «العميل بيعمل طلب والطلب فيه منتجات». اكتب تحت كل اسم إيه اللي بيميزه.

العميل ممكن يعمل كذا طلب، بس الطلب عندنا يخص عميل واحد. عشان كده هنحط رقم العميل جوه الطلب. طب والمنتجات؟ الطلب ممكن يبقى فيه كذا منتج، والمنتج ممكن يظهر في كذا طلب. لو جربت تحط أرقام المنتجات في خانة واحدة وبينهم فواصل، هتحط كمية كل منتج فين؟ ولو غيرت ترتيب الأرقام بالغلط هتعرف ترجع الكمية الصح لإيه؟

هنا بنعمل Table وسيطة زي order_lines. سجل فيها رقم الطلب ورقم السطر وكود المنتج والكمية وسعر البيع وقتها. الطلب 101 فيه سطر أول قطعتين من A بسعر خمسين وسطر تاني قطعة من B بعشرين. كده تقدر تجيب التلات قطع وتقدر تحسب المية وعشرين. خلي المفتاح رقم الطلب ورقم السطر مع بعض. لو اتكرر A في نفس الفاتورة بعرض مختلف لسه تقدر تميز السطرين.

افترض إنك محتفظ بسعر النهارده في جدول المنتجات. مينفعش تعدل سعر A لستين وترجع تحسب فواتير السنة اللي فاتت بالسعر الجديد. سعر البيع المسجل جوه البند حقيقة تخص عملية معينة، وسعر الكتالوج الحالي حقيقة تخص المنتج دلوقتي. الاتنين اسمهم سعر، لكن وجودهم في مكانين مبرر. الفكرة من تنظيم الجداول إنك تعرف أنهي حقيقة تتكتب فين ومين مسؤول يغيرها.

#### من جدول كبير لحد 3NF

ابدأ بصف معناه بند في فاتورة ومفتاحه رقم الفاتورة ورقم السطر. لو عندك أكتر من منتج في خلية ومش عارف تحسب كمية منتج بعينه، فك البنود وخلي كل خانة قيمة واحدة حسب النموذج اللي اخترته. دي أول خطوة لفهم 1NF. لو عنوان الفاتورة بيتكرر مع كل بند، اسأل هل رقم السطر ليه أي تأثير على العنوان؟ العنوان تابع للفاتورة وحدها، فطلعه لجدول الطلبات عشان تفصل الاعتماد على جزء من المفتاح المركب. دي فكرة 2NF.

دلوقتي جدول الطلبات فيه رقم العميل واسمه الحالي. لو الاسم الحالي بيتحدد برقم العميل، كل ما العميل يغير اسمه محتاج تعدل طلباته كلها. نقل الاسم لجدول العملاء بيحل الاعتماد غير المباشر ده وبيوضح جزء مهم من 3NF. مش كل نص مكرر عيب في التصميم. لو المتجر مطلوب منه يثبت الاسم اللي اتكتب على الفاتورة وقت إصدارها، دي حقيقة مختلفة عن الاسم الحالي.

جرّب على عميل لسه مسجل ومعملش طلب. في الجدول الكبير مش هتعرف تضيفه من غير ما تخترع فاتورة. بعد الفصل بقى تقدر تضيفه وتحتفظ بيه حتى لو مفيش معاملات.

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

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 05](../../Quizzes/05.md) · [Module assignment · 03](../../Assignments/03.md)

[← 18](../../Lectures/18-grouping-and-having/README.md) · [All sessions](../../README.md) · [20 →](../../Lectures/20-subqueries-and-ctes/README.md)
