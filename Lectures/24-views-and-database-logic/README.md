# 24 · Views and Database Logic

SQL and Database Management　/　[← 23](../../Lectures/23-indexes-and-query-plans/README.md) · [All sessions](../../README.md) · [25 →](../../Lectures/25-mongodb-documents-and-aggregation/README.md)

## أكتب تعريف المدفوع في كل تقرير ولا أوحّده؟

View Query مسمى. Materialized View بتخزن ناتج محتاج Refresh حسب المحرك. Function بترجع قيمة أو Table وProcedure مناسبة لتنفيذ خطوات. Trigger بيتنفذ عند حدث زي INSERT فممكن يخفي شغل عن القارئ.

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
