# 08 · Python Types and Operators

Programming Essentials　/　[← 07](../../Lectures/07-quality-governance-and-reliability/README.md) · [All sessions](../../README.md) · [09 →](../../Lectures/09-conditions-and-loops/README.md)

## ليه 80 + 20 ساعات يطلع 8020؟

القيمة اللي جاية من CSV غالبًا str. علامة الجمع بين نصين بتوصلهم. بستخدم int للعدد الصحيح وDecimal لو محتاج دقة عشرية في الفلوس. None غياب قيمة و0 قيمة فعلية.

## A CSV row is a collection of strings

تعالى نبص على سطر بالشكل ده. العميل رقمه 007، اشترى قطعتين، وسعر القطعة 12.50، واخد خصم مكتوب 0. لو فتحت الملف في Excel ممكن البرنامج يختار أنواع من نفسه. في Python مع csv.DictReader الاختيار لسه عندك. قبل ما أكتب عملية حسابية هبص على القيمة باستخدام repr عشان تبان المسافات وعلامات التنصيص.

```python
row = {"customer": "007", "qty": "2", "price": "12.50", "discount": "0"}
print(repr(row["customer"]), type(row["qty"]).__name__)
print(row["qty"] * 3)
print(int(row["qty"]) * 3)
```

أول عملية ضرب هتطلع 222 كنص. Python عارف يكرر String عدد صحيح من المرات. عشان كده العملية اشتغلت من غير Error رغم إن إجابة 222 قطعة بعيدة جدًا عن اللي عايزينه. تاني عملية هتطلع 6 لأنك فسّرت القيمة كعدد قبل ما تستخدمها.

### Decide what zero means

لو عندي Discount اختياري وعايز أطبّق خصم افتراضي 5 لما الخانة متتملاش، جرب تشوف نتيجة `int("0") or 5`. هتطلع 5. قيمة الصفر بعد التحويل بتتعامل كـFalse فـor هياخد البديل. لو العميل اتكتبله صفر عن قصد يبقى إحنا اديناله خصم محدش وافق عليه. عشان أحلها بفرّق بين القيمة الغايبة والقيمة اللي موجودة وبتساوي صفر.

```python
from decimal import Decimal
row = {"customer": "007", "qty": "2", "price": "12.50", "discount": "0"}
raw = row["discount"].strip()
discount = Decimal("5") if raw == "" else Decimal(raw)
total = int(row["qty"]) * Decimal(row["price"]) - discount
print(row["customer"], total)
```

الـOutput هيبقى 007 و25.00. سبت رقم العميل زي ما هو لأن مفيش عملية حسابية هتتعمل عليه. لو عايز أجرّب الكود صح هبدّل discount مرة بنص فاضي ومرة بمسافتين ومرة بصفر. الأول والتاني لازم يطلعوا 20 والتالت 25. بعد كده جرّب -3. هتلاقي الإجمالي زاد. التحويل نجح لكن الـBusiness Rule لسه محتاجة Validation تمنع خصم سالب لو المتجر مش بيسمح بيه.

## Parse at the boundary

الـCSV بيحفظ 012 و12.00 و0 كلهم كنص. لو أول واحدة كود فرع هسيبها زي ما هي، ولو التانية مبلغ محتاج أجمعه هحوّله. الـType اللي أختاره تابع لمعنى الحقل. متسيبش شكل أول صف يقرر نوع الـColumn كله.

في Python التعبير bool('False') بيرجع True لأن الـString فيها حروف. ده بيعمل مشكلة لو الـAPI بيبعت is_paid كنص. اعمل Mapping صريح من 'true' و'false' بعد توحيد الحروف، وأي قيمة تانية سجلها Unknown بدل ما تخمن.

في الحسابات المالية جرّب Decimal('0.1') من النص الأصلي. لو حولته float وبعدين Decimal هتنقل التقريب معاك. اتفق كمان هتقرّب كل سطر ولا آخر الفاتورة، لأن الترتيب يغيّر الناتج.

### Worked example

جرّب جمع النصين الأول وبعدها حوّل كل واحد لوحده. تحويل الناتج بعد الدمج هيديك 8020 كرقم. خد بالك إن float بيخزن كسور كتير بتقريب ثنائي.

### Lab files

[practice.py](practice.py)

```python
from decimal import Decimal
a, b = "80", "20"
print(a+b, int(a)+int(b))
print(Decimal("0.1")+Decimal("0.2"))
assert int(a)+int(b) == 100
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
8020 100
0.3
```

### Follow the code

[trace.py](trace.py)

```python
from decimal import Decimal, ROUND_HALF_UP
values = [Decimal("0.005")] * 3
def money(x):
    return x.quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)
print(sum(money(x) for x in values))
print(money(sum(values)))
```

#### Output

```text
0.03
0.02
```

جرّب 0.004 مكان 0.005. ملحوظة صغيرة، هنا استخدمنا Decimal من نص عشان اختبارنا عن التقريب نفسه.

### Try it yourself

حوّل القيم النصية 0 و12 وفراغ لمبالغ صحيحة أو None.

<details>
<summary>Show walkthrough</summary>

استخدم int(s) if s.strip() else None. الناتج [0, 12, None]. النص غير الرقمي يحتاج مسار خطأ مستقل.

جرّب الكود مستقلًا.

```python
values = ["0","12"," "]
print([int(s) if s.strip() else None for s in values])
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 02](../../Quizzes/02.md) · [Module assignment · 02](../../Assignments/02.md)

[← 07](../../Lectures/07-quality-governance-and-reliability/README.md) · [All sessions](../../README.md) · [09 →](../../Lectures/09-conditions-and-loops/README.md)
