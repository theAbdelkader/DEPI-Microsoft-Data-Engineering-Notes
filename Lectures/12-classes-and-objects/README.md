# 12 · Classes and Objects

Programming Essentials　/　[← 11](../../Lectures/11-functions-and-errors/README.md) · [All sessions](../../README.md) · [13 →](../../Lectures/13-rest-apis-and-json/README.md)

## إزاي أشغل عدادين لملفين في نفس الوقت من غير تداخل؟

الـClass تعريف للسلوك والـData، والـObject نسخة مستقلة. ‎__init__ بيجهز الحالة وself بيرجع للنسخة الحالية. Encapsulation بتجمع التعديل وشرطه في method واحدة.

## Separate state from behavior

أنا محتاج أتابع عدد الـRows اللي قبلتها من كل ملف. أقدر أعمل متغير لكل ملف، بس أول ما الملفات تكتر هكرر نفس المنطق. الـClass بتديني طريقة أعمل بيها نسخة لكل ملف، وأحط فيها العدادات والـMethods اللي بتغيّرهم.

لما أكتب a.reject(104)، Python بيمرّر a كأول Argument للـMethod، وده اللي بنسميه self. لو كتبت b = a فالاتنين بيشاوروا على نفس الـObject. عشان أبدأ حالة مستقلة فعلًا لازم أنادي Counter() تاني.

لو عندي CSVReader وAPIReader وكل واحد عنده read بترجع Rows بنفس الشكل، أقدر أكتب خطوة تنظيف واحدة بتتعامل مع الاتنين. قبل ما أستخدم Inheritance أسأل نفسي هل محتاج أشارك تنفيذ حقيقي ولا بس محتاج نفس شكل الخرج؟

### Worked example

لو كل عداد عنده self.errors خاص بيه، رفض صف في ملف A مش هيغيّر B. لو عرّفت قائمة mutable على مستوى الكلاس وبتعدلها، النسخ هتشارك نفس القائمة.

### Lab files

[practice.py](practice.py)

```python
class Counter:
    def __init__(self):
        self.errors = []

    def reject(self, row):
        self.errors.append(row)

a, b = Counter(), Counter()
a.reject(104)
print(a.errors, b.errors)
assert not b.errors
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
[104] []
```

### Follow the code

[trace.py](trace.py)

```python
class Batch:
    def __init__(self):
        self.errors = []
a = Batch()
b = a
c = Batch()
a.errors.append(104)
saved = a.errors.copy()
print(b.errors,c.errors)
a.errors.clear()
print(b.errors,saved)
```

#### Output

```text
[104] []
[] [104]
```

إحنا معدّلناش b بشكل مباشر. التغيير وصله عشان نفس الـObject.

### Try it yourself

اعمل عداد يقبل قيم موجبة وصفر ويرفض السالب، وجرب نسختين.

<details>
<summary>Show walkthrough</summary>

ابدأ total وrejected في __init__ لكل نسخة. مرّر [5,-1] للأولى و[0,7] للتانية. المتوقع (5,1) و(7,0).

جرّب الكود مستقلًا.

```python
class AmountCounter:
    def __init__(self):
        self.total = self.rejected = 0
    def add(self,n):
        if n < 0:
            self.rejected += 1
        else:
            self.total += n

for values in ([5,-1],[0,7]):
    counter = AmountCounter()
    for x in values:
        counter.add(x)
    print(counter.total,counter.rejected)
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 03](../../Quizzes/03.md) · [Module assignment · 02](../../Assignments/02.md)

[← 11](../../Lectures/11-functions-and-errors/README.md) · [All sessions](../../README.md) · [13 →](../../Lectures/13-rest-apis-and-json/README.md)
