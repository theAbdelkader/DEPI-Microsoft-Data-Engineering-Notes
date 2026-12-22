# 14 · Relational Design

SQL and Database Management　/　[← 13](../../Lectures/13-rest-apis-and-json/README.md) · [All sessions](../../README.md) · [15 →](../../Lectures/15-sql-dialects-and-ddl/README.md)

## ينفع أحط اسم العميل في كل طلب وخلاص؟

الـTable بيمثل كيان أو علاقة. Primary Key بيميز الصف وForeign Key بيربطه بمفتاح موجود. في علاقة 1:N عميل واحد يقدر يعمل طلبات كتير فبنحط customer_id ناحية الطلبات. ERD رسم للكيانات والعلاقات.

## From a spreadsheet to tables

تخيل Excel Sheet كل Row فيها منتج جوه Order. عندي Order 101 فيه كيبورد وماوس. لو خليت order_id هو الـPrimary Key لوحده، الـDatabase هترفض تاني Row. ولو خزنت المنتجين في خانة واحدة، كل مرة أدور على منتج معين هحتاج أفك النص.

أول خطوة أسمّي الـGrain. عندي صف للعميل في Customers، صف للطلب في Orders وصف لكل بند في OrderLines. المفتاح المركب (order_id,line_no) بيخليني أكرر المنتج لو اتباع بعرضين. الـForeign Key يمنع تسجيل بند لطلب مش موجود طالما القيد متفعّل والمفتاح مطلوب.

بص على الاعتماديات. تاريخ الطلب بيتحدد من order_id بس، فوجوده في سطور مفتاحها مركب بيعمل Partial Dependency. ننقله لـOrders. المدينة الحالية تتحدد من customer_id، فلو حطيناها في Orders يبقى فيه اعتماد غير مباشر. لكن مدينة التوصيل وقت الشراء معلومة تخص الطلب حتى لو العميل نقل بعدين.

### Worked example

عميل 1 ظهر في 3 طلبات. لو كررت المدينة وغيرتها في صف واحد هتعمل Update Anomaly. في 1NF بنحفظ قيم ذرية، 2NF بنمنع اعتماد صفة على جزء من مفتاح مركب، و3NF بنعالج التبعيات الانتقالية غير المناسبة.

```mermaid
flowchart TD
    A[Customers] -->|1 to many| B[Orders]
    B -->|1 to many| C[Order lines]
    D[Products] -->|1 to many| C
```

### Lab files

[postgresql.sql](postgresql.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الـTables مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
SELECT c.id, c.city, o.id AS order_id
FROM customers c LEFT JOIN orders o ON o.customer_id=c.id
ORDER BY c.id, o.id;
```

الناتج المتوقع بنفس ترتيب الـColumns في نسخة PostgreSQL

```text
(1, 'Cairo', 101)
(1, 'Cairo', 103)
(1, 'Cairo', 105)
(2, 'Giza', 102)
(3, 'Cairo', 104)
(4, 'Suez', NULL)
```

### Query walkthrough

الـQueries دي بالنتايج على نفس الـFixture. افتح [workshop.sql](workshop.sql) وشغّله لوحده في اتصال PostgreSQL جديد. جرب تتوقع عدد الـRows قبل كل خطوة.

#### Cardinality

```sql
SELECT customer_id, COUNT(*) AS orders_count
FROM orders GROUP BY customer_id ORDER BY customer_id;
```

| customer_id | orders_count |
|---|---|
| 1 | 3 |
| 2 | 1 |
| 3 | 1 |

الـID بيتكرر ناحية الطلبات عادي. في Customers نفس التكرار هيكسر الـPrimary Key.

#### Missing children

```sql
SELECT id FROM customers c
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id=c.id);
```

| id |
|---|
| 4 |

وجود عميل معندوش طلب مش مخالفة للـFK. اتجاه القيد مهم.

### Try it yourself

افصل Table order_id وcustomer_id وcity وline_no وproduct_id وqty لعلاقات سليمة.

<details>
<summary>Show walkthrough</summary>

Customers(id,city) وOrders(id,customer_id) وLines(order_id,line_no,product_id,qty). بافتراض المدينة الحالية تابعة للعميل. عنوان الشحن التاريخي يتخزن بشكل مستقل.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 04](../../Quizzes/04.md) · [Module assignment · 03](../../Assignments/03.md)

[← 13](../../Lectures/13-rest-apis-and-json/README.md) · [All sessions](../../README.md) · [15 →](../../Lectures/15-sql-dialects-and-ddl/README.md)
