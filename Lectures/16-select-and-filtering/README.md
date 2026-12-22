# 16 · Select and Filtering

SQL and Database Management　/　[← 15](../../Lectures/15-sql-dialects-and-ddl/README.md) · [All sessions](../../README.md) · [17 →](../../Lectures/17-nulls-and-aggregation/README.md)

## إزاي أرجّع أغلى طلبين مدفوعين من غير نتيجة تتغير كل مرة؟

SELECT بيحدد الـColumns، FROM المصدر، WHERE بتفلتر الـRows وORDER BY بترتب. DESC تنازلي. عند تعادل المبلغ ضيف id لكسر التعادل. SQL Server بيستخدم TOP، والاتنين التانيين بيدعموا LIMIT.

## Start with a question you can answer by hand

المطلوب من محلل البيانات «هاتلي أرقام الطلبات اللي اتدفعت في أول يومين من الشهر، قيمتها على الأقل 80، والأكبر ييجي الأول». خلّينا نقرأ المطلوب ونكتب كل جزء في سطر. هنفترض إن المقصود الطلبات المنشأة في اليومين وحالتها حاليًا paid، لأن معندناش تاريخ دفع منفصل. كلمة «على الأقل» معناها المساواة داخلة.

```sql
SELECT id AS order_number, amount
FROM orders
WHERE status = 'paid'
  AND day >= '2026-01-01'
  AND day <  '2026-01-03'
  AND amount >= 80
ORDER BY amount DESC, id ASC;
```

نفّذ الجزء اللي بينشئ الـTables في ملف الجلسة الأول. بعد كده متستعجلش وتشغّل كل حاجة. اكتب جنب كل Order في الـCSV نتيجة كل شرط. أنا بحب أعملها كده لأن الغلط في الـFilter مش لازم يظهر في شكل Error.

| ID | Paid? | In range? | Amount ≥ 80? | Keep? |
|---|---|---|---|---|
| 101 | yes | yes | yes | yes |
| 102 | yes | yes | yes | yes |
| 103 | no | yes | no | no |
| 104 | no | yes | unknown | no |
| 105 | yes | no | yes | no |

هتلاقي إن 105 مدفوع ومبلغه مناسب، بس خارج الفترة. لو انت متوقع ظهور 3، شيل شرط التاريخ وشوف هل ده اللي رجّعه. الطريقة دي بتخليك تختبر فرضية واحدة كل مرة.

### Why stop before January 3?

الـday هنا نص مكتوب بتنسيق سنة ثم شهر ثم يوم وخانات ثابتة، فالترتيب النصي شغال في العينة. لو اتحول لـTimestamp، شرط «لحد يوم 2» المكتوب أصغر من أو يساوي منتصف ليل 2 يناير هيفوّت بقية اليوم. لما تقول أقل من بداية يوم 3، كده أي وقت جوه يوم 2 يدخل حتى لو فيه أجزاء من الثانية. والـBatch اللي بعد كده تبدأ من 3 من غير تداخل.

### What happens to the table?

AS بيغيّر اسم العمود في النتيجة اللي هتتبعت للقارئ. لو رجعت تعمل SELECT order_number FROM orders هتكتشف إن العمود الأصلي لسه اسمه id. وبنفس الفكرة ORDER BY بيرتب الناتج المطلوب، مش وعد إن قراءة الـTable المرة اللي بعدها هتطلع بنفس الترتيب. عشان كده أي Query هتستخدمها في Report محتاج ترتيب ثابت لازم تصرّح بالترتيب جوه الـQuery نفسها.

## Read a query from the inside

افتح ملف المحرك اللي بتشتغل عليه ونفّذ جزء إنشاء الـTables الأول. ابدأ بـ SELECT * FROM orders وشوف الـ5 Rows. بعد كده اكتب الـColumns اللي محتاجها بالاسم. لو بكرة زاد عمود في المصدر، شكل النتيجة اللي بعتها للتقرير هيفضل ثابت.

اكتب WHERE status='paid' AND amount>=100 OR customer_id=2. الـAND ليها أولوية أعلى، فالعميل 2 هيدخل حتى لو الطلب ملغي. الـData الحالية مش هتفضح الغلطة لأن طلبه مدفوع فعلًا. حط الأقواس حوالين اختيار المبلغ أو العميل بعد شرط الحالة.

الـORDER BY بيحدد العرض، وLIMIT أو TOP بيقص النتيجة. لو عايز أعلى صفين هحتاج أفصل التعادل بـid. لو عايز كل اللي اتعادلوا على المركز التاني يبقى قص صفين مش هيكفي وهنستخدم RANK بعدين.

### Worked example

المبلغ 80 متكرر للطلبين 102 و105. ترتيب amount DESC ثم id ASC بيختار 101 و102. BETWEEN شامل الحدين وIN للاختيار من مجموعة وLIKE للبحث بنمط.

### First SELECT

```sql
SELECT id, amount FROM orders;
SELECT DISTINCT status FROM orders;
SELECT id, amount FROM orders WHERE status = 'paid';
SELECT id FROM orders WHERE status IN ('paid','pending') AND amount >= 100;
```

الأولى بتعرض عمودين لخمس طلبات. التانية بتشيل تكرار الحالة من العرض. التالتة هترجع 3 طلبات. الأخيرة هترجع 101 بس. في LIKE علامة % لأي عدد حروف و_ لحرف واحد. نفّذ السطور في نفس التبويب بعد إنشاء الـTables بتاعة التدريب.

### Lab files

[mysql8.sql](mysql8.sql) · [postgresql.sql](postgresql.sql) · [sql-server.sql](sql-server.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الـTables مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
SELECT id, amount
FROM orders
WHERE status='paid'
ORDER BY amount DESC, id ASC
LIMIT 2;
```

الناتج المتوقع بنفس ترتيب الـColumns في نسخة PostgreSQL

```text
(101, 120)
(102, 80)
```

### Query walkthrough

الـQueries دي بالنتايج على نفس الـFixture. افتح [workshop.sql](workshop.sql) وشغّله لوحده في اتصال PostgreSQL جديد. جرب تتوقع عدد الـRows قبل كل خطوة.

#### Projection

```sql
SELECT id, amount FROM orders ORDER BY id;
```

| id | amount |
|---|---|
| 101 | 120 |
| 102 | 80 |
| 103 | 40 |
| 104 | NULL |
| 105 | 80 |

اختيار الـColumns لوحده محافظ على عدد السطور.

#### Distinct amounts

```sql
SELECT DISTINCT amount FROM orders WHERE amount IS NOT NULL ORDER BY amount;
```

| amount |
|---|
| 40 |
| 80 |
| 120 |

DISTINCT بتشتغل على كل الـColumns المختارة. زوّد id وهتلاقي التكرار رجع.

#### Pattern

```sql
SELECT id,status FROM orders WHERE status LIKE 'p%' ORDER BY id;
```

| id | status |
|---|---|
| 101 | paid |
| 102 | paid |
| 104 | pending |
| 105 | paid |

pending وpaid بيبدأوا بنفس الحرف. استخدم مساواة لو محتاج paid فقط.

#### Top two

```sql
SELECT id,amount FROM orders
WHERE status='paid' AND amount BETWEEN 80 AND 120
ORDER BY amount DESC,id LIMIT 2;
```

| id | amount |
|---|---|
| 101 | 120 |
| 102 | 80 |

غيّر اتجاه id وشوف الاختيار بين الطلبين المتساويين.

### Try it yourself

هات المدفوع من 80 إلى 120 بالترتيب العكسي للـid عند التعادل.

<details>
<summary>Show walkthrough</summary>

WHERE status='paid' AND amount BETWEEN 80 AND 120 ORDER BY amount DESC, id DESC. الناتج 101 ثم 105 ثم 102.

نفّذ بعد إنشاء جداول الجلسة.

```sql
SELECT id,amount FROM orders
WHERE status='paid' AND amount BETWEEN 80 AND 120
ORDER BY amount DESC,id DESC;
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 04](../../Quizzes/04.md) · [Module assignment · 03](../../Assignments/03.md)

[← 15](../../Lectures/15-sql-dialects-and-ddl/README.md) · [All sessions](../../README.md) · [17 →](../../Lectures/17-nulls-and-aggregation/README.md)
