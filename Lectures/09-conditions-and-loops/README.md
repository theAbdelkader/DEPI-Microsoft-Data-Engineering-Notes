# 09 · Conditions and Loops

Programming Essentials　/　[← 08](../../Lectures/08-python-types-and-operators/README.md) · [All sessions](../../README.md) · [10 →](../../Lectures/10-collections-and-complexity/README.md)

## أعمل إيه لو قابلت طلب ملغي وسط الملف؟

if بتختار فرع وelif بتختبر البديل لو الأول فشل. for بتمر على العناصر، وwhile بتستمر طول ما الشرط محقق. continue بتفوّت العنصر الحالي وbreak بتنهي الحلقة كلها.

## Write the rule before writing the loop

واحد بعتلك ملف فيه طلبات وطلب منك «احسب المدفوع وسجّل أي حاجة بايظة». لو بدأت بسطر بيحوّل المبلغ لرقم، أول صف فاضي ممكن يوقف الملف. ولو بدأت بفلتر paid وطلعت على طول، ممكن تسيب صفوف حالتها مش معروفة من غير ما حد ياخد باله. ترتيب الشروط هو اللي هيحدد كل صف هيروح فين.

أنا بقسم الحالات على ورقة الأول. حالة مش ضمن اللي عارفها تروح للمراجعة. حالة معروفة ولسه مدفعتش تخرج من حساب الإيراد. حالة مدفوعة بمبلغ ناقص تروح لمشكلة من نوع تاني. لو عديت التلاتة دول أقدر أضيف المبلغ. جرّب على أرقام صحيحة غير سالبة في المثال الصغير ده.

```python
rows = [("paid", "12"), ("pending", ""), ("paid", ""), ("new", "4"), ("paid", "0")]
total = accepted = 0
issues = []
for line, (status, raw) in enumerate(rows, start=2):
    if status not in {"paid", "pending", "cancelled"}:
        issues.append((line, "status"))
        continue
    if status != "paid":
        continue
    if not raw.isdecimal():
        issues.append((line, "amount"))
        continue
    accepted += 1
    total += int(raw)
print(total, accepted, issues)
```

بدأنا العد من 2 لأننا بنفترض إن أول سطر Header وكل Record في سطر. هتلاقي الإجمالي 12 وعدد المقبول 2، والمشاكل في 4 و5. الطلب الأخير اتعد حتى لو مغيرش الفلوس. لو بتراجع شغل زميلك وبتبص على الـTotal بس، ممكن متكتشفش إنه مستبعد كل الطلبات المجانية.

### When the loop should stop

الفرق بين break وcontinue بيبان لما أدور على أول صف فيه مشكلة. لو هدفي أطلع عينة واحدة للمطور وأوقف القراءة، break مناسب. لو بجهز تقرير بعدد الأخطاء في كل الملف، لازم أكمل. وقبل ما أستبدل for بـwhile أبقى عارف مين هيغيّر الشرط. مع API ممكن next يتكرر، ومع ملف عادي الـIterator نفسه بيتقدم. اختيار الحلقة مرتبط بطريقة انتهاء المصدر.

## Trace the loop

قبل ما أشوف الـTotal ببص على اللي بيتغير بعد كل لفة. في الطلب 101 هبدأ من صفر وأوصل 120. بعد 102 أبقى 200. الطلب 103 ملغي فالمجموع ثابت. 104 معلّق وثابت برضه. بعد 105 أوصل 280.

لو بحوّل amount لـint أول ما أدخل الحلقة، هقف عند 104 لأن فيه String فاضية. أنا أصلًا مش هستخدم المبلغ لو الطلب مش paid. يبقى في حساب الإيراد أفلتر الحالة قبل التحويل. لو بعمل Quality Report لكل الحالات هكتب فحص مستقل عشان متضيعش المشكلة.

في while خلي بالك من continue قبل تحديث المؤشر. لو واقف على الطلب الملغي وكل لفة بتقول فوّته من غير ما تزود المؤشر هتفضل واقف عنده. مع for على الـRows الانتقال للعنصر اللي بعده بيحصل تلقائي.

### Worked example

في بيانات التدريب الملغي رقمه 103. لو وقفت عنده هتفقد الطلب 105. مع continue هتعدّي الملغي وتكمل، وافحص الحالة قبل ما تجمع المبلغ.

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
