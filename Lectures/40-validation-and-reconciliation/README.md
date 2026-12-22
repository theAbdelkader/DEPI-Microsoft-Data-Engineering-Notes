# 40 · Validation and Reconciliation

Data Pipelines　/　[← 39](../../Lectures/39-incremental-loads-and-cdc/README.md) · [All sessions](../../README.md) · [41 →](../../Lectures/41-talend-jobs/README.md)

## وصل 1000 صف واتكتب 997. التلاتة الباقيين راحوا فين؟

بحدد قواعد على مستوى الصف والدفعة. Rejected Rows بتحتفظ بالمرجع والسبب. Reconciliation مقارنة المصدر بالناتج لنفس النطاق. Schema Drift تغيير أعمدة أو أنواع. بميّز بين عمود اختياري جديد واختفاء مفتاح مطلوب.

## When two reports agree and both are wrong

في اجتماع المراجعة هتسمع «المجموعين زي بعض وعدد السطور صح، نقدر ننشر». فخلينا نجرب نكون محققين شوية. المصدر بيقول إن أحمد دفع 120 وسلمى دفعت 80، والوجهة بتقول العكس. المجموع 200 والعدد 2، وحتى مجموعة معرّفات الطلبات سليمة. لو التقرير لمجموع الشركة بس مش هتلاحظ. لو هترجع مبلغ لكل عميل هتبعت فلوس غلط.

الحل إنك تختار المستوى اللي له معنى في المطابقة. مثال صغير ينفع تشغله في PostgreSQL في أي اتصال تدريب من غير ما تنشئ Tables.

```sql
WITH src(id,amount) AS (VALUES (101,120),(102,80),(103,0),(104,NULL::int)),
     dst(id,amount) AS (VALUES (101,80),(102,120),(104,0),(105,0))
SELECT COALESCE(s.id,d.id) AS id,
       s.amount AS expected, d.amount AS actual,
       CASE WHEN s.id IS NULL THEN 'extra'
            WHEN d.id IS NULL THEN 'missing'
            WHEN s.amount IS DISTINCT FROM d.amount THEN 'changed'
            ELSE 'same' END AS finding
FROM src s FULL OUTER JOIN dst d ON s.id=d.id
ORDER BY COALESCE(s.id,d.id);
```

101 و102 اتبدلت مبالغهم. 103 مفقود رغم إن قيمته صفر. 105 زيادة وقيمته برضه صفر. 104 موجود في الناحيتين بس اتغير من مجهول لصفر. لاحظ إن القيم المعروفة في الناحيتين مجموعها 200. لو استخدمت علامة <> لوحدها على الـAmount مش هتمسك حالة 104 لأن مقارنة NULL مش بترجع True. هنا IS DISTINCT FROM بتدينا مقارنة صريحة حتى مع القيم الناقصة.

### Start with uniqueness

لو الـID متكرر في الناحيتين، الـFULL JOIN ممكن يعمل كل التباديل. قبل ما تتشغل بعدد اختلافات المبالغ، اختبر GROUP BY id HAVING COUNT(*) > 1 على كل مصدر لوحده. لو التكرار طبيعي عشان الطلب له دفعتين، يبقى أصلاً id لوحده مش مفتاح الدفع. إما تزود payment_id أو توحّد المستوى اللي بتقارنه.

### What should stop publication?

لو مفيش فرق غير تأخير مقبول في آخر خمس دقايق، قارن نطاق مقفول من الجانبين وسجّل بقية الصفوف كحالات معلّقة. لو فيه تبديل بين عملاء في يوم مقفول، اوقف النشر وحدد أول خطوة دخل عندها الاختلاف. اعمل نفس المقارنة بعد الـExtract وبعد الـTransform. أول نقطة يظهر عندها الفرق هي أحسن مكان تبدأ منه التحقيق.

## Catch a balanced error

امسك IDs المدفوع بالترتيب 101 و102 و105. أول اتنين من يوم 1 والتالت من يوم 3. واستبدل 105 بنسخة 102. الإجمالي 280 والعدد 3 قبل وبعد، لكن كل الـRevenue بقى محسوب على يوم 1.

عدّ ظهور كل ID في المصدر والوجهة. 102 ظاهر مرة في المصدر ومرتين في الهدف، و105 ظاهر مرة وصفر. لو استخدمت set بس هتلاحظ إن 105 اختفى، لكن فرق الـCounts هو اللي هيقولك أنهي ID زاد. ده سبب اختيار Counter في اللاب.

ممكن كل الـIDs تفضل سليمة والـAmounts تتبدل بين عميلين. بعد فحص المفاتيح اعمل مقارنة قيمة بقيمة على نفس المفتاح مع تمييز NULL عن صفر. لو الـTarget متجمع، جمّع المصدر لنفس الـGrain ونفس فترة القطع قبل المقارنة.

### Worked example

1000 صف = 990 مقبول + 7 مكرر مستبعد + 3 مرفوض لو الفئات منفصلة. في Upsert عدد المقبول مش لازم يساوي الزيادة في حجم الـTable. قارن المبالغ والمفاتيح كمان.

### Lab files

[practice.py](practice.py)

```python
from pathlib import Path
data = Path(__file__).resolve().parents[2] / 'data'
import csv
with (data / 'orders.csv').open(encoding='utf-8', newline='') as f:
    orders = list(csv.DictReader(f))
from collections import Counter
src = Counter(r['id'] for r in orders)
bad = orders[:-1] + [orders[1]]
dst = Counter(r['id'] for r in bad)
print('missing',src-dst,'extra',dst-src)
assert len(bad)==len(orders) and dst!=src
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
missing Counter({'105': 1}) extra Counter({'102': 1})
```

### Try it yourself

اكتب فحوصات تمنع نشر ملف ناقص فيه صف مكرر وآخر مفقود بنفس السعر.

<details>
<summary>Show walkthrough</summary>

افحص required columns، ثم uniqueness، ثم الفرق في الاتجاهين بين مفاتيح المصدر والهدف. أوقف النشر واعزل الدفعة لو ظهر فرق.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 10](../../Quizzes/10.md) · [Module assignment · 07](../../Assignments/07.md)

[← 39](../../Lectures/39-incremental-loads-and-cdc/README.md) · [All sessions](../../README.md) · [41 →](../../Lectures/41-talend-jobs/README.md)
