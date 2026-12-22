# 20 · Subqueries and CTEs

SQL and Database Management　/　[← 19](../../Lectures/19-joins-and-fanout/README.md) · [All sessions](../../README.md) · [21 →](../../Lectures/21-window-functions/README.md)

## إزاي أقارن كل عميل بمتوسط إجماليات العملاء؟

Subquery Query جوه Query. CTE نتيجة مسماة بتعيش لمدة statement واحدة وبتسهل فصل مراحل الحساب. Correlated Subquery بتشير لصف خارجي. كتابة WITH مش ضمان لتخزين النتيجة أو تسريعها.

## A subquery has a shape

لما أحط Query جوه Query تانية بتعامل مع الناتج كأنه جزء هيركب في مكان معين. لو بعد علامة أكبر من، أنا غالبًا مستني قيمة واحدة. لو بعد IN، مستني مجموعة قيم. ولو بعد FROM أقدر أتعامل مع Table كاملة بشرط أسميها وأبقى عارف أعمدتها. أغلب الأخطاء اللي بتحصل هنا إني ببص على النص ومش متخيل شكل الـResult.

شغّل دي على بيانات التدريب. هتلاقي العميل 1 عنده أكتر من مبلغ، فلو استخدمت الجزء اللي جوه كأنه قيمة واحدة في PostgreSQL هتاخد Error. إضافة LIMIT 1 عشان تسكّت الخطأ من غير ORDER BY وتعريف واضح للقيمة المطلوبة ممكن تحول المشكلة لإجابة عشوائية.

```sql
SELECT amount FROM orders
WHERE customer_id = 1 AND status = 'paid'
ORDER BY id;
```

لو السؤال «مين اشترى بنفس قيمة أي طلب مدفوع للعميل الأول؟» اعمل IN. لو السؤال «مين اشترى بأكبر من أكبر دفعة للعميل الأول؟» محتاج MAX. لو السؤال «هل فيه طلب للعميل الأول بنفس مبلغ الصف الحالي؟» هتلاقي EXISTS بترجعك للسؤال مباشرة.

```sql
SELECT o.id, o.customer_id, o.amount
FROM orders o
WHERE o.customer_id <> 1 AND o.status = 'paid'
  AND EXISTS (
      SELECT 1 FROM orders ref
      WHERE ref.customer_id = 1 AND ref.status = 'paid'
        AND ref.amount = o.amount
  );
```

الطلب 102 قيمته 80 وهيلقى تطابق مع 105. لو ضفت للعميل الأول طلب مدفوع جديد بـ80، نتيجة EXISTS لسه صف واحد للطلب 102. لو عملت INNER JOIN على القيمة هتلاقيه مرتين. السبب إن EXISTS بيجاوب هل لقيت على الأقل صف واحد، ومش بينقل كل تطابق للخارج.

### One common review trick

سمّي كل طرف باسم واضح واكتب اسم الطرف قبل أي Column في الـSubquery المرتبطة. لو قارنت ref.amount بنفسه بدل ما تقارنه بـo.amount، الشرط هينجح لأي مبلغ معروف. ضيف طلب جديد للعميل 2 بقيمة 999. المفروض ميدخلش. لو ظهر يبقى الـQuery بتسأل عن وجود أي مبلغ للعميل 1 من غير ما تربطه بالمبلغ الحالي.

## Reason about the inner result

قبل ما أحط Query جوه واحدة تانية، بشغّل اللي جوه لوحدها. لو راجع رقم واحد ينفع أقارن بيه مباشرة. لو راجع عمود فيه أكتر من صف أستخدم IN حسب السؤال. لو اللي يهمني وجود صف بس أستخدم EXISTS.

في سؤال مين دفع أكتر من متوسط إجماليات العملاء، نتيجة أول CTE فيها صفين (1,200) و(2,80). طبقة تانية ترجع AVG يساوي 140. الطبقة الأخيرة تقارن كل صف من الاتنين بالـ140. إطلاق اسم totals على أول نتيجة بيخليني أراجعها بسهولة.

في NOT EXISTS اربط الـSubquery بالعميل الحالي. لو نسيت o.customer_id=c.id، الـSubquery هتسأل هل فيه أي عملية دفع في الشركة كلها. طالما فيه واحدة، NOT EXISTS هتبقى False لكل العملاء ومش هيرجع حد.

### Worked example

الأول اجمع المدفوع لكل عميل دافع. عندي 200 و80. المتوسط 140. أقارن بالمستوى ده، لو استخدمت AVG على الطلبات مباشرة هيبقى 93.33.

### Lab files

[mysql8.sql](mysql8.sql) · [postgresql.sql](postgresql.sql) · [sql-server.sql](sql-server.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الـTables مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
WITH totals AS (
    SELECT customer_id, SUM(amount) AS revenue
    FROM orders WHERE status='paid' GROUP BY customer_id
)
SELECT * FROM totals WHERE revenue > (SELECT AVG(1.0*revenue) FROM totals);
```

الناتج المتوقع بنفس ترتيب الـColumns في نسخة PostgreSQL

```text
(1, 200)
```

### Query walkthrough

الـQueries دي بالنتايج على نفس الـFixture. افتح [workshop.sql](workshop.sql) وشغّله لوحده في اتصال PostgreSQL جديد. جرب تتوقع عدد الـRows قبل كل خطوة.

#### Average order

```sql
SELECT id,amount FROM orders WHERE status='paid' AND amount>
(SELECT AVG(amount) FROM orders WHERE status='paid');
```

| id | amount |
|---|---|
| 101 | 120 |

المقارنة هنا بين طلب ومتوسط طلبات.

#### Customer average

```sql
SELECT a.id,a.amount FROM orders a WHERE a.status='paid' AND a.amount>
(SELECT AVG(b.amount) FROM orders b WHERE b.customer_id=a.customer_id AND b.status='paid');
```

| id | amount |
|---|---|
| 101 | 120 |

النتيجة هنا شبه الأولى بالصدفة. جرّب مبلغ 102 يساوي 300. طلب العميل الوحيد عمره ما هيعدّي متوسطه لوحده.

### Try it yourself

هات العملاء اللي معندهمش أي طلب مدفوع باستخدام NOT EXISTS.

<details>
<summary>Show walkthrough</summary>

لكل عميل ابحث عن صف بنفس customer_id وحالة paid واعكس EXISTS. يرجع 3 و4. NOT IN ممكن يتأثر بقيمة NULL في الـQuery الداخلية.

نفّذ بعد إنشاء جداول الجلسة.

```sql
SELECT id FROM customers c WHERE NOT EXISTS (
    SELECT 1 FROM orders o WHERE o.customer_id=c.id AND o.status='paid'
) ORDER BY id;
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 05](../../Quizzes/05.md) · [Module assignment · 03](../../Assignments/03.md)

[← 19](../../Lectures/19-joins-and-fanout/README.md) · [All sessions](../../README.md) · [21 →](../../Lectures/21-window-functions/README.md)
