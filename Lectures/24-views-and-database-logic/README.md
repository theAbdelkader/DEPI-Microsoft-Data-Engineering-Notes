# 24 · Views and Database Logic

SQL and Database Management　/　[← 23](../../Lectures/23-indexes-and-query-plans/README.md) · [All sessions](../../README.md) · [25 →](../../Lectures/25-mongodb-documents-and-aggregation/README.md)

## أكتب تعريف المدفوع في كل تقرير ولا أوحّده؟

View Query مسمى. Materialized View بتخزن ناتج محتاج Refresh حسب المحرك. Function بترجع قيمة أو Table وProcedure مناسبة لتنفيذ خطوات. Trigger بيتنفذ عند حدث زي INSERT فممكن يخفي شغل عن القارئ.

## One business definition, several consumers

لو المالية بتكتب status='paid' والتسويق بيكتب status<>'cancelled'، أول طلب pending هيعمل فرق. أحيانًا الاتنين صح لأن التسويق مهتم بالطلبات المفتوحة. اللي يبوّظ الدنيا إن الاتنين يسموا الناتج Revenue. قبل ما أعمل View بكتب اسم دقيق ووصف لمستوى الصف وتاريخ القياس.

```sql
CREATE TEMP VIEW paid_orders AS
SELECT id AS order_id, customer_id, day AS order_day, amount
FROM orders
WHERE status = 'paid';

SELECT customer_id, SUM(amount) AS paid_total
FROM paid_orders
GROUP BY customer_id ORDER BY customer_id;
```

ده مثال PostgreSQL بعد الـSetup بتاع الجلسة. الـView لسه فيها Order لكل Row. بالتالي فريق يقدر يجمع حسب العميل وفريق تاني حسب اليوم. لو عملتها متجمعة حسب اليوم من البداية، مش هتعرف ترجع تعرض العملاء من الـView نفسها. طريقة تصميم الـInterface بتحدد نوع الأسئلة المتاحة.

### Watch what changes

في نفس الاتصال افتح BEGIN وعدّل الطلب 104 وخلي حالته paid والمبلغ 60. اعمل SELECT SUM(amount) FROM paid_orders. المفروض تشوف 340 لأنك بتقرا داخل نفس المعاملة اللي كتبت التغيير. اعمل ROLLBACK واقرا تاني، هترجع 280. الـView العادية بتقدم تعريف للقراءة، فمفيش خطوة منفصلة لازم تعملها لمزامنة نسخة من النتيجة.

لو عندك Dashboard محتاجة تجميع معقد جدًا كل دقيقة بس مقبول الأرقام تتأخر ساعة، ممكن تستخدم Materialized View وتتفق على ميعاد Refresh. وقتها اعرض آخر نجاح للتحديث. لو تحديث الساعة 10 فشل، كون الQuery على النسخة القديمة شغال مش معناه إن أرقام الساعة 10 موجودة.

### Know when a trigger is surprising

افترض إنك بتسجل أي تعديل للمبلغ في Audit Table. Trigger على التعديل يقدر يشوف القيمة القديمة والجديدة حتى لو حد كتب التعديل من مكان مختلف عن الـApplication. طب لو عملت UPDATE لمليون Row؟ Trigger على مستوى الصف ممكن يتنفذ مليون مرة. اختبر دفعة واقعية وراجع تكلفة كتابة سجل المراجعة وسلوك الـRollback قبل ما تستغرب إن عملية بسيطة بقت بطيئة.

## Decide when to compute

لو 4 تقارير عندهم نفس شرط المبيعات، تعديل الشرط في 3 ونسيانه في الرابع هيعمل فرق صعب تلاحظه. بحط تعريف موحد في View وأخلي كل Report يختار الفترة المطلوبة. راجع صلاحيات المصدر وطريقة تنفيذ الـView في المحرك قبل الاعتماد عليها لإخفاء أعمدة.

لو الـQuery بتجمع سنة كاملة وكل شوية حد بيشغلها، Materialized View في PostgreSQL ممكن توفر قراءة متكررة مقابل مساحة ووقت Refresh. لو آخر تحديث الساعة 8 ودفعة اتسجلت 8:01، نتيجة 8:05 هتفضل قديمة لحد التحديث التالي. اظهر وقت التحديث مع الناتج.

الـFunction مناسبة لحساب بنستخدمه في Expression زي تحويل وحدة. الـProcedure مناسبة لسلسلة خطوات زي إغلاق فترة. الـTrigger مفيد لتسجيل تغيير تلقائي، بس لازم اللي بيشخّص بطء INSERT يعرف إنه بيتشغّل مع كل تغيير حسب تعريفه.

### Worked example

اعمل View للمدفوع فقط. لو اتغيرت حالة 104 هتتغير نتيجة الـQuery العادية مع رؤية التعديل. نسخة متخزنة محتاجة سياسة تحديث واضحة. UNION بيشيل الـRows المتطابقة وUNION ALL بيحتفظ بيها.

### Lab files

[postgresql.sql](postgresql.sql)

افتح اتصال تدريب جديد وشغّل ملف محرك واحد كامل. الـTables مؤقتة. تاريخ اليوم نص بصيغة ISO لتسهيل المقارنة بين المحركات.

```sql
CREATE TEMP VIEW sales_daily AS
SELECT day, SUM(amount) AS revenue FROM orders WHERE status='paid' GROUP BY day;
SELECT * FROM sales_daily ORDER BY day;
```

الناتج المتوقع بنفس ترتيب الـColumns في نسخة PostgreSQL

```text
('2026-01-01', 200)
('2026-01-03', 80)
```

### Try it yourself

صمّم واجهة قراءة تعرض اليوم والإيراد فقط لفريق المتابعة.

<details>
<summary>Show walkthrough</summary>

View تجمع paid حسب day. امنح الفريق SELECT على الـView فقط وفق صلاحيات المحرك. النتائج 200 و80 من غير كشف معرّفات العملاء.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 06](../../Quizzes/06.md) · [Module assignment · 04](../../Assignments/04.md)

[← 23](../../Lectures/23-indexes-and-query-plans/README.md) · [All sessions](../../README.md) · [25 →](../../Lectures/25-mongodb-documents-and-aggregation/README.md)
