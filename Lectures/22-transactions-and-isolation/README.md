# 22 · Transactions and Isolation

SQL and Database Management　/　[← 21](../../Lectures/21-window-functions/README.md) · [All sessions](../../README.md) · [23 →](../../Lectures/23-indexes-and-query-plans/README.md)

## لو اتخصم رصيد ومفيش تسجيل للدفع، إيه اللي ناقص؟

Transaction بتجمع خطوات في وحدة. Atomicity كلها أو ولا خطوة، Consistency الحفاظ على القيود، Isolation تنظيم التداخل، Durability بقاء ما تم اعتماده. COMMIT يثبت وROLLBACK يلغي التعديلات غير المعتمدة.

## What the second connection can see

الـTransaction مش بس زرار تراجع لما الكود يقع. تخيل إنك بتشغّل تقرير فيه Query بتجيب عدد الطلبات وQuery بعدها مباشرة بتجيب إجماليها. في النص دخل طلب جديد. لو الاتنين شافوا لحظتين مختلفتين ممكن تقسم مبلغ 6 طلبات على عدد 5. كل Query لوحدها رجعت نتيجة صحيحة والـMetric النهائية غلط.

جرّب السيناريو على الورق الأول. الحساب كان فيه 100. اتصال A فتح Transaction وقرأ الرصيد. اتصال B زوّده 30 وعمل COMMIT، وبعدين A قرأ الرصيد تاني. في PostgreSQL مع Read Committed، كل SELECT مستقلة جوه A بتاخد Snapshot عند بداية الـStatement. ممكن الأول تشوف 100 والتاني 130.

| Step | Connection A | Connection B |
|---|---|---|
| 1 | BEGIN | |
| 2 | Read 100 | |
| 3 | | Write 130 |
| 4 | Read 100 | Still uncommitted |
| 5 | | COMMIT |
| 6 | Read 130 at Read Committed | |

لو A بدأت بـRepeatable Read في PostgreSQL وثبتت الـSnapshot من أول قراءة، القراءة الأخيرة تفضل 100 في نفس المثال. لما تنهي المعاملة وتبدأ قراءة جديدة هتشوف التعديل. خليك فاكر إن الجداول الـTEMP في تدريباتنا بتخص الاتصال نفسه، فمتفتحش تبويب تاني على TEMP وتتوقع يشاركها. عشان كده المثال ده محاكاة لترتيب أحداث على Table مشتركة، واللاب اللي تحت شغال في اتصال واحد.

### Can I solve it with one statement?

لو المطلوب عدد ومجموع على نفس الصفوف، غالبًا أقدر أرجّعهم في SELECT واحدة. كده قللت فرصة الاختلاف ومن غير ما أسيب Transaction طويلة مفتوحة طول الوقت اللي المستخدم بيقرا فيه شاشة التقرير. لو فعلًا محتاج أكتر من خطوة على نفس اللحظة، حدد الـIsolation Level حسب المحرك واختبر بسيناريو متزامن.

في عمليات الكتابة التفكير بيختلف. لو حدين حاولوا يحجزوا آخر قطعة، القراءة المتسقة لوحدها مش وعد إن الاتنين مش هيوافقوا على الحجز. هنحتاج تحديث مشروط أو حماية مناسبة للصفوف، ومعالجة التعارض لو المحرك رفض إحدى العمليات.

## Two sessions one item

تخيّل عندك اتصالين A وB، كل واحد قرأ stock=1. الأول حسب 1 ناقص 1 وكتب صفر. التاني عمل نفس الحساب من النسخة اللي معاه وكتب صفر. الرقم النهائي مش سالب، لكن اتأكد حجزين على قطعة واحدة.

خلّي التحقق والخصم في Statement واحدة UPDATE inventory SET stock=stock-1 WHERE id=7 AND stock>0. لازم تتأكد من عدد الـRows المتأثرة قبل تسجيل الحجز. لو المحرك رجّع تعارض عزل راجع سياسة إعادة المعاملة كلها. ما تعتبرش مجرد نهاية الـQuery تأكيد حجز.

في Read Committed ممكن نفس SELECT تدي نتايج مختلفة داخل نفس الـTransaction بعد Commit من حد تاني. في مستويات أقوى بيختلف التعامل حسب الـEngine. لو عندك تحويل بين حسابين امسك الموارد بنفس الترتيب كل مرة لتقليل احتمال Deadlock.

### Worked example

لو اتنين قرأوا مخزون 1 قبل الخصم، ممكن الاتنين يحجزوا. نفّذ UPDATE مشروط بـstock>0 وافحص عدد الـRows المتأثرة جوه نفس المعاملة. مستويات العزل بتحدد إيه اللي الـTransactions تشوفه.

### DML in PostgreSQL

بعد إعداد Data الملف، شغّل الكتلة كلها في نفس الاتصال.

```sql
BEGIN;
INSERT INTO orders VALUES (106,2,50,'pending','2026-01-04');
UPDATE orders SET status='paid' WHERE id=106;
DELETE FROM orders WHERE id=106 AND status='pending';
SELECT status FROM orders WHERE id=106;
ROLLBACK;
```

الحذف هيأثر على صفر صف لأن الحالة اتغيرت. الـQuery جوه المعاملة هيشوف paid. بعد التراجع مش هتلاقي 106. جرّب دايمًا SELECT بنفس شرط التعديل الأول.

### Lab files

[postgresql.sql](postgresql.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الـTables مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
BEGIN;
UPDATE orders SET amount=130 WHERE id=101;
SELECT SUM(amount) FROM orders WHERE status='paid';
ROLLBACK;
SELECT SUM(amount) FROM orders WHERE status='paid';
```

الناتج المتوقع بنفس ترتيب الـColumns في نسخة PostgreSQL

```text
(290,)
(280,)
```

### Savepoint lab

شغّل [workshop.sql](workshop.sql) في اتصال جديد بDatabase تدريب. عندك حسابين فيهم 100 و50. هنجرّب الخصم والإضافة ونرجع فيهم عشان نفهم الـTransaction بتشوف إيه.

```sql
CREATE TEMP TABLE accounts(id INTEGER PRIMARY KEY, balance INTEGER NOT NULL CHECK(balance>=0));
INSERT INTO accounts VALUES (1,100),(2,50);
BEGIN;
UPDATE accounts SET balance=balance-30 WHERE id=1 AND balance>=30;
SELECT * FROM accounts ORDER BY id;
SAVEPOINT after_debit;
UPDATE accounts SET balance=balance+30 WHERE id=2;
SELECT * FROM accounts ORDER BY id;
ROLLBACK TO SAVEPOINT after_debit;
SELECT * FROM accounts ORDER BY id;
ROLLBACK;
SELECT * FROM accounts ORDER BY id;
```

| Step | Account 1 | Account 2 | Total |
|---|---:|---:|---:|
| Start | 100 | 50 | 150 |
| Debit | 70 | 50 | 120 |
| Credit | 70 | 80 | 150 |
| Roll back to savepoint | 70 | 50 | 120 |
| Roll back transaction | 100 | 50 | 150 |

الـSAVEPOINT اتحط بعد الخصم. عشان كده الرجوع ليه لغى الإضافة بس. لو عملنا COMMIT ساعتها كنا هنثبّت رصيد ناقص 30. في المثال ده بنعرض المراحل من جوه نفس الاتصال. في تحويل حقيقي لازم نراجع عدد الـRows المتأثرة في كل خطوة ونرفض تثبيت أي نتيجة غير متوازنة.

### Try it yourself

اكتب خطوات تحويل 30 من حساب رصيده 20 لآخر من غير خلق فلوس.

<details>
<summary>Show walkthrough</summary>

ابدأ معاملة، اخصم بشرط الرصيد يكفي. صفر صفوف اتعدلت يبقى ROLLBACK قبل إضافة أي مبلغ. لو نجح الخصم تحقق من تحديث المستلم قبل COMMIT.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 06](../../Quizzes/06.md) · [Module assignment · 04](../../Assignments/04.md)

[← 21](../../Lectures/21-window-functions/README.md) · [All sessions](../../README.md) · [23 →](../../Lectures/23-indexes-and-query-plans/README.md)
