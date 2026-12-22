# 40 · Validation and Reconciliation

Data Pipelines　/　[← 39](../../Lectures/39-incremental-loads-and-cdc/README.md) · [All sessions](../../README.md) · [41 →](../../Lectures/41-talend-jobs/README.md)

## وصل 1000 صف واتكتب 997. التلاتة الباقيين راحوا فين؟

بحدد قواعد على مستوى الصف والدفعة. Rejected Rows بتحتفظ بالمرجع والسبب. Reconciliation مقارنة المصدر بالناتج لنفس النطاق. Schema Drift تغيير أعمدة أو أنواع. بميّز بين عمود اختياري جديد واختفاء مفتاح مطلوب.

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
