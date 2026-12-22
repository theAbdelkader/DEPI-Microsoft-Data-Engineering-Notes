# 15 · SQL Dialects and DDL

SQL and Database Management　/　[← 14](../../Lectures/14-relational-design/README.md) · [All sessions](../../README.md) · [16 →](../../Lectures/16-select-and-filtering/README.md)

## لو اتعلمت SQL Server هبدأ من الصفر في MySQL؟

DDL بتحدد شكل الـTable زي CREATE وALTER. DML بتغيّر صفوفه وDCL بتدير الصلاحيات وTCL بتتحكم في الـTransactions. SSMS واجهة لإدارة SQL Server والـEngine هو اللي بينفذ.

## Understand what the engine actually enforces

وأنا بكتب أول Table بيكون سهل أبدأ من أسماء الأعمدة وأنسى اللي هيحصل لو اتنين حاولوا يدخلوا نفس الـPayment في نفس الوقت. افترض إن كل واحد عمل SELECT الأول وملقاش العملية. بعدها الاتنين دخلوا INSERT. لو الحماية الوحيدة موجودة في كود الـApplication، ممكن الاتنين ينجحوا. الـUnique Constraint بيحط القاعدة في المكان اللي بيشوف كل الكتابات.

```sql
CREATE TEMP TABLE receipts (
    id INTEGER PRIMARY KEY,
    provider VARCHAR(20) NOT NULL,
    external_id VARCHAR(40) NOT NULL,
    amount DECIMAL(12,2) NOT NULL CHECK (amount > 0),
    UNIQUE (provider, external_id)
);

INSERT INTO receipts VALUES (1, 'bank_a', 'X7', 100);
INSERT INTO receipts VALUES (2, 'bank_b', 'X7', 100);
SELECT provider, external_id, amount FROM receipts ORDER BY id;
```

المثال لـPostgreSQL في اتصال تدريب جديد. الاتنين هيدخلوا لأن الزوج مختلف. لو بدلت bank_b بـbank_a مع إن الـID المحلي لسه مختلف، هتشوف تعارض على الـUnique. عشان تجرّب كل خطأ لوحده شغّل كل تجربة مستقلة بعد الصفين الصحيحين في وضع Auto-commit.

| New values | Expected outcome |
|---|---|
| 3, bank_a, X7, 80 | Duplicate business key |
| 3, bank_a, X8, 0 | CHECK violation |
| 3, bank_a, X8, NULL | NOT NULL violation |
| 1, bank_c, X9, 70 | Duplicate primary key |

### When requirements change

بعد أسبوع طلبوا عملة كل عملية. لو الـTable مليانة، إضافة currency إجباري محتاجة نعرف عملة القديم. لو حطيت Default لكل التاريخ لمجرد إن النموذج الجديد بيدي EGP بشكل افتراضي، ممكن تقلب مبيعات بعملة تانية من غير ما تعرف. ضيف العمود في مرحلة انتقالية، رجّع العملة من المصدر، عدّ الحالات اللي لسه ناقصة، وبعدين فعّل القيد لما تبقى متأكد من القيم.

وده مكان مفيد نفهم فيه الفرق بين ALTER اللي بيغيّر تعريف الـTable، وUPDATE اللي بيغيّر القيم. لو المشروع فيه أكتر من خدمة بتكتب، اتفق مين هيبدأ يبعت العملة وإمتى، وإلا ممكن التغيير السليم على الـDatabase يوقف كاتب قديم.

## Choose constraints on purpose

قبل ما أكتب CREATE TABLE بفكر إيه اللي مستحيل أقبله حتى لو الـApplication فيه Bug. مينفعش Payment من غير Order، ومينفعش نفس عملية الدفع تتسجل مرتين. ده يخليني أحتاج NOT NULL وForeign Key وUnique على معرّف العملية عند مزوّد الدفع.

لو payment_id بيتولد عندي تلقائي، إعادة نفس الرسالة ممكن تاخد رقم جديد وتعدّي. احتفظ بـprovider وexternal_id واعمل عليهم Unique مع بعض لو كل مزود عنده ترقيم مستقل. مجرد توليد ID محلي مش حل للتكرار.

في التدريب جرّب INSERT صحيح وبعده حالة واحدة غلط كل مرة. ده بيخليك تعرف أنهي Constraint اشتغل. لو جرّبت صف فيه 3 مشاكل وصلك أول Error بس، ده مش معناه إن الباقي متسموح. اختبر كمان الـDELETE على Parent ليه Children قبل ما تقرر سياسة الحذف.

### Worked example

في SQL Server المفتاح التلقائي غالبًا IDENTITY، في MySQL اسمه AUTO_INCREMENT وفي PostgreSQL ينفع GENERATED AS IDENTITY. استخدمنا IDs صريحة لنفس الـData عشان المقارنة تبقى عادلة.

### Table definition

```sql
CREATE TABLE payments (
    payment_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    amount DECIMAL(12,2) NOT NULL CHECK (amount > 0),
    FOREIGN KEY (order_id) REFERENCES orders(id)
);
```

ده مقطع شرح لـTable دائم في Database تدريب فيها orders دائم. كل سطر دفع له مفتاحه، وطلب واحد ينفع يتقسم على دفعتين. في DECIMAL(12,2) الرقم 12 هو إجمالي الخانات ومنهم خانتين بعد العلامة. ALTER لتعديل البنية. DELETE بيحذف صفوف حسب شرط وDROP بيشيل الكيان نفسه. صلاحيات GRANT وREVOKE محتاجة حساب إدارة مناسب.

### Lab files

[mysql8.sql](mysql8.sql) · [postgresql.sql](postgresql.sql) · [sql-server.sql](sql-server.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الـTables مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
SELECT id, amount FROM orders WHERE amount IS NULL;
```

الناتج المتوقع بنفس ترتيب الـColumns في نسخة PostgreSQL

```text
(104, NULL)
```

### Query walkthrough

الـQueries دي بالنتايج على نفس الـFixture. افتح [workshop.sql](workshop.sql) وشغّله لوحده في اتصال PostgreSQL جديد. جرب تتوقع عدد الـRows قبل كل خطوة.

#### Inspect inserted rows

```sql
SELECT * FROM payments ORDER BY payment_id;
```

| payment_id | order_id | amount |
|---|---|---|
| 1 | 101 | 70 |
| 2 | 101 | 50 |
| 3 | 102 | 70 |

شوف Order 101 اتقسم دفعتين بمفتاحين مختلفين.

#### Reconcile

```sql
SELECT o.id, o.amount, SUM(p.amount) AS received
FROM orders o JOIN payments p ON o.id=p.order_id
GROUP BY o.id,o.amount ORDER BY o.id;
```

| id | amount | received |
|---|---|---|
| 101 | 120 | 120 |
| 102 | 80 | 70 |

الـFK ضمن إن الطلب موجود. تطابق القيمة محتاج Check مستقل. الطلب 102 لسه ناقصه 10.

### Try it yourself

صمّم Table دفعات بمفتاح فريد ومبلغ موجب وإشارة لطلب موجود.

<details>
<summary>Show walkthrough</summary>

payment_id PRIMARY KEY مع order_id NOT NULL REFERENCES orders(id) وamount DECIMAL(12,2) NOT NULL CHECK(amount>0). جرّب رفض مفتاح مكرر وصفر.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 04](../../Quizzes/04.md) · [Module assignment · 03](../../Assignments/03.md)

[← 14](../../Lectures/14-relational-design/README.md) · [All sessions](../../README.md) · [16 →](../../Lectures/16-select-and-filtering/README.md)
