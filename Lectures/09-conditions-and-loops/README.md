# 09 · Conditions and Loops

Programming Essentials　/　[← 08](../../Lectures/08-python-types-and-operators/README.md) · [All sessions](../../README.md) · [10 →](../../Lectures/10-collections-and-complexity/README.md)

## أعمل إيه لو قابلت طلب ملغي وسط الملف؟

if بتختار فرع وelif بتختبر البديل لو الأول فشل. for بتمر على العناصر، وwhile بتستمر طول ما الشرط محقق. continue بتفوّت العنصر الحالي وbreak بتنهي الحلقة كلها.

## Trace the loop

قبل ما أشوف الـTotal ببص على اللي بيتغير بعد كل لفة. في الطلب 101 هبدأ من صفر وأوصل 120. بعد 102 أبقى 200. الطلب 103 ملغي فالمجموع ثابت. 104 معلّق وثابت برضه. بعد 105 أوصل 280.

لو بحوّل amount لـint أول ما أدخل الحلقة، هقف عند 104 لأن فيه String فاضية. أنا أصلًا مش هستخدم المبلغ لو الطلب مش paid. يبقى في حساب الإيراد أفلتر الحالة قبل التحويل. لو بعمل Quality Report لكل الحالات هكتب فحص مستقل عشان متضيعش المشكلة.

في while خلي بالك من continue قبل تحديث المؤشر. لو واقف على الطلب الملغي وكل لفة بتقول فوّته من غير ما تزود المؤشر هتفضل واقف عنده. مع for على الـRows الانتقال للعنصر اللي بعده بيحصل تلقائي.

### Worked example

في Dataنا الملغي رقمه 103. لو وقفت عنده هتفقد الطلب 105. مع continue هتعدّي الملغي وتكمل، وافحص الحالة قبل ما تجمع المبلغ.

### Lab files

[practice.py](practice.py)

```python
from pathlib import Path
data = Path(__file__).resolve().parents[2] / 'data'
import csv
with (data / 'orders.csv').open(encoding='utf-8', newline='') as f:
    orders = list(csv.DictReader(f))
total = 0
for row in orders:
    if row['status'] != 'paid':
        continue
    total += int(row['amount'])
print(total)
assert total == 280
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
280
```

### Follow the code

[trace.py](trace.py)

```python
total = 0
for key,status,amount in [(101,'paid','120'),(102,'paid','80'),
    (103,'cancelled','40'),(104,'pending',''),(105,'paid','80')]:
    before = total
    if status == 'paid':
        total += int(amount)
    print(key, status, before, total)
```

#### Output

```text
101 paid 0 120
102 paid 120 200
103 cancelled 200 200
104 pending 200 200
105 paid 200 280
```

في كل سطر الرقم قبل الأخير هو اللي دخلنا بيه الحلقة. جرّب تخلي 104 مدفوع. دلوقتي تحويل النص الفاضي لازم يتعالج صراحة.

### Try it yourself

احسب عدد المدفوع والملغي والمعلّق مع فصل الطلبات المدفوعة عن باقي المبالغ.

<details>
<summary>Show walkthrough</summary>

زود عداد كل حالة مرة لكل صف واجمع لو الحالة paid فقط. النتيجة 3 و1 و1 والإجمالي 280.

ضيف السطور دي في آخر practice.py.

```python
from collections import Counter
counts = Counter(row["status"] for row in orders)
print(counts)
assert counts == {"paid":3,"pending":1,"cancelled":1}
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 03](../../Quizzes/03.md) · [Module assignment · 02](../../Assignments/02.md)

[← 08](../../Lectures/08-python-types-and-operators/README.md) · [All sessions](../../README.md) · [10 →](../../Lectures/10-collections-and-complexity/README.md)
