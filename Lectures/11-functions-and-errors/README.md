# 11 · Functions and Errors

Programming Essentials　/　[← 10](../../Lectures/10-collections-and-complexity/README.md) · [All sessions](../../README.md) · [12 →](../../Lectures/12-classes-and-objects/README.md)

## أرجّع صفر لو تحويل المبلغ فشل؟

الدالة بتاخد Parameters وقت التعريف وArguments وقت النداء. return بيرجّع نتيجة يقدر كود تاني يستخدمها. الاستثناء Exception بيسمح أفصل الـData اللي فيها مشكلة عن المسار الطبيعي. بمسك الخطأ المتوقع بس.

## Design a function somebody else can call

خلينا نكتب Function بتحسب صافي الفاتورة. أول سؤال هسأله لنفسي وأنا براجع التوقيع ده `net(100, 10, 5)`. هل العشرة شحن ولا خصم؟ ولو الاتنين من النوع int، الـType Checker لوحده مش هيلحق إني بدلتهم. أسهل حاجة أعملها إني أفرض كتابة الاسم للحاجات اللي ممكن تتلخبط.

```python
def net(amount: int, *, shipping: int = 0, discount: int = 0) -> int:
    if min(amount, shipping, discount) < 0:
        raise ValueError("negative input")
    if discount > amount:
        raise ValueError("discount exceeds subtotal")
    return amount - discount + shipping

print(net(100, shipping=10, discount=5))
```

النجمة هنا معناها إن اللي بعدها لازم يتبعت بالاسم. لو كتبت `net(100, 10, 5)` Python هيوقفك قبل التنفيذ. جرب تبدّل shipping وdiscount في النداء الصحيح. هتطلع 95 بدل 105. الاتنين أرقام شكلها منطقي، وعشان كده الـTests لازم تبقى بأرقام مش متساوية.

### Decide who owns the error

الدالة دي متعرفش إذا كانت شغالة على طلب من API ولا صف من CSV. هي تعرف إن الخصم أكبر من المسموح وترفع ValueError. اللي بيقرا الـCSV يعرف رقم السطر فممكن يسجله في قائمة رفض ويكمل. واجهة API ممكن تستخدم نفس السبب عشان ترجع رسالة مفهومة للعميل. لو الدالة نفسها قررت تطبع على الشاشة وترجع صفر هتفرض سياسة واحدة على الاستخدامين.

افترض إن الشحن جاي من خدمة تانية وبتفشل أحيانًا. لو الخدمة فشلت، متستدعيش الدالة من غير shipping لمجرد إن فيه Default. الشحن المجاني قرار مختلف عن إنك معرفتش تجيب سعر الشحن. من هنا بيفرق شكل الـContract عن تفاصيل الكود.

جرب 3 حدود. خصم مساوي لقيمة البضاعة وشحن 10 لازم يرجع 10. خصم أكبر بجنيه واحد لازم يترفض. قيمة صفر وخصم صفر من غير شحن لازم ترجع صفر. بالتلاتة دول اختبرت معنى المساواة، واتجاه الشرط، والتعامل مع صفر سليم.

## Function contract

دالة تحويل مبلغ المفروض تعمل إيه لو قابلت 'bad'؟ لو رجّعت None للفراغ وللنص التالف، اللي بيناديها مش هيعرف يفرق بينهم. ممكن أتفق إن الفراغ يرجع None والنص الغلط يطلع ValueError وأخلّي حلقة قراءة الملف تسجل رقم الصف.

افصل parse_amount عن قراءة الملف. كده أقدر أجربها على خمس قيم من غير ما أفتح CSV. وقت النداء ممكن أسمّي الـArgument صراحة خصوصًا لو فيه أكتر من Boolean. لو عندي **kwargs براجع المفاتيح المسموحة عشان غلطة حرف متعديش في صمت.

مشكلة تانية في def collect(x, errors=[]). الـDefault بيتعمل مرة وقت تعريف الـFunction فممكن تلاقي أخطاء ملف امبارح في تشغيل النهارده في نفس الـProcess. ابدأ بـNone واعمل list جديدة جوه لما ميتبعتش واحدة.

### Worked example

لو كتبت int('bad') هيطلع ValueError. صف فيه خطأ ممكن يتعزل، إنما غياب عمود المبلغ من الملف كله سبب لإيقاف الدفعة Fail Fast. ‎*args بيجمع معاملات موضعية و**kwargs بيجمع المسماة.

### Lab files

[practice.py](practice.py)

```python
def parse_amount(value: str) -> int:
    return int(value.strip())

for index, value in enumerate(['12','bad','0'], start=1):
    try:
        print(parse_amount(value))
    except ValueError:
        print('invalid row',index)
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
12
invalid row 2
0
```

### Follow the code

[trace.py](trace.py)

```python
def collect(x, errors=None):
    if errors is None:
        errors = []
    errors.append(x)
    return errors

print(collect('A'))
print(collect('B'))
shared = []
collect('A',shared)
print(collect('B',shared))
```

#### Output

```text
['A']
['B']
['A', 'B']
```

الـList المشتركة هنا قرار من اللي نادى الدالة. قارن ده بالـDefault اللي بيتعمل مرة واحدة.

### Try it yourself

صمّم دالة تستقبل 12 وbad و0 كنصوص وتفصل المرفوضات.

<details>
<summary>Show walkthrough</summary>

حوّل كل نص بـint داخل try والتقط ValueError مع رقم الصف. النتيجة [12,0] ومرفوض واحد في الصف الثاني.

جرّب الكود مستقلًا.

```python
good, bad = [], []
for i, s in enumerate(["12","bad","0"],1):
    try:
        good.append(int(s))
    except ValueError:
        bad.append((i,s))
print(good,bad)
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 03](../../Quizzes/03.md) · [Module assignment · 02](../../Assignments/02.md)

[← 10](../../Lectures/10-collections-and-complexity/README.md) · [All sessions](../../README.md) · [12 →](../../Lectures/12-classes-and-objects/README.md)
