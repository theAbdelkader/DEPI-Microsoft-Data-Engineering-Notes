# 36 · Generators and Files

Advanced Python　/　[← 35](../../Lectures/35-merge-and-groupby/README.md) · [All sessions](../../README.md) · [37 →](../../Lectures/37-python-data-jobs/README.md)

## ملف أكبر من الـRAM، أقرأه إزاي؟

Iterable ينفع أطلب منه Iterator. الـIterator بيفتكر وصل لفين. الدالة اللي فيها yield بتطلع عنصر وتستنى. مع with الملف بيتقفل عند الخروج. list comprehension مناسبة لو الناتج ينفع يتخزن كله.

## Stream a large file

لو الملف 8 GB والـMemory المتاحة 2 GB، أول سؤال هل لازم أشوف كله مرة واحدة؟ لو عايز Count وSum أقدر أقرأ Row وأعدّيها وأحتفظ برقمين. الـGenerator بيوقف عند yield ويرجع يكمل من مكانه وقت ما تطلب قيمة تانية.

مع with open جوه الـGenerator، الملف بيتفتح وقت بدء التكرار. لو حوّلت الناتج لـlist رجعت تاني محتاج تخزن كل القيم. ومع CSV استخدم newline فارغ وDictReader عشان يتعامل مع الفواصل داخل نص مقتبس صح.

بعض العمليات محتاجة ذاكرة بتكبر مع عدد المفاتيح. لو بعمل GroupBy حسب 10 مدن ممكن أحتفظ بـ10 مجاميع. لو بعمل Dedup لعشرات الملايين من الـIDs مش هيكفي إني أقرأ سطر سطر. فكر في تقسيم حسب المفتاح أو Table عليه Unique Index.

### Worked example

CSV سهل التبادل، JSON مناسب للتداخل، وParquet عمودي مفيد لاختيار أعمدة قليلة. لو هحسب الإجمالي أحتاج عداد ومجموع بس. لو هعمل distinct كامل، مجموعة المفاتيح نفسها ممكن تكبر.

### Lab files

[practice.py](practice.py)

```python
from pathlib import Path
data = Path(__file__).resolve().parents[2] / 'data'
import csv

def paid():
    with (data/'orders.csv').open(encoding='utf-8',newline='') as source:
        for row in csv.DictReader(source):
            if row['status']=='paid':
                yield int(row['amount'])

stream = paid()
first, second = sum(stream), sum(stream)
print(first,second)
assert (first,second)==(280,0)
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
280 0
```

### Follow the code

[trace.py](trace.py)

```python
batches=[[100],[10,20,None],[None,None]]
total=count=0
for batch in batches:
    known=[v for v in batch if v is not None]
    total+=sum(known)
    count+=len(known)
    print(total,count)
print(round(total/count,2) if count else None)
```

#### Output

```text
100 1
130 3
130 3
43.33
```

المساحة الإضافية للـknown هنا بحجم Batch واحدة. لو الـSource فعليًا كبير اقرأ Batch في كل مرة.

### Try it yourself

احسب متوسط المدفوع على دفعتين أحجامهم مختلفة من غير تخزين كل الطلبات.

<details>
<summary>Show walkthrough</summary>

احتفظ بالمجموع والعدد. (200,2) و(80,1) يدوا 280 على 3. متوسط المتوسطات 90 غلط هنا.

ضيف السطور دي في آخر practice.py.

```python
total = count = 0
for value in paid():
    total += value
    count += 1
print(total/count if count else None)
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 09](../../Quizzes/09.md) · [Module assignment · 06](../../Assignments/06.md)

[← 35](../../Lectures/35-merge-and-groupby/README.md) · [All sessions](../../README.md) · [37 →](../../Lectures/37-python-data-jobs/README.md)
