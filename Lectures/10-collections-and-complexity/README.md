# 10 · Collections and Complexity

Programming Essentials　/　[← 09](../../Lectures/09-conditions-and-loops/README.md) · [All sessions](../../README.md) · [11 →](../../Lectures/11-functions-and-errors/README.md)

## أعرف إزاي إن الـID اتكرر من غير ما ألف على كل اللي فات؟

List مرتبة وتسمح بالتكرار، tuple ثابتة البنية، set للقيم الفريدة، dict بيربط مفتاح بقيمة. البحث في list خطي O(n) وفي set متوسطه O(1) مقابل ذاكرة إضافية.

## The difference between membership and identity

لو سألتك «الطلب 101 اتكرر؟» تقدر ترد بـTrue أو False. طب أول مرة كان مبلغه كام؟ اتكرر في أنهي سطر؟ النسخة التانية بنفس المبلغ؟ هنا الـset مش هتحتفظ بكل اللي محتاجه. دي أول نقطة بحددها لما أختار Data Structure. إيه المعلومة اللي هحتاج أرجعلها بعد ما السطر يعدّي؟

```python
events = [(101, 120), (102, 80), (101, 120), (102, 85)]
first = {}
for position, (key, value) in enumerate(events):
    if key not in first:
        first[key] = (position, value)
        continue
    old_pos, old_value = first[key]
    kind = "replay" if value == old_value else "conflict"
    print(key, old_pos, position, kind)
```

خلّي بالك إن 101 هتتسجل replay بين مكان 0 و2، و102 هتتسجل conflict بين 1 و3. لو كنت كل مرة بعمل first[key] = value وخلاص، كنت هتخسر الدليل اللي يفرق بين إعادة لنفس الرسالة وتعديل جديد. الـDictionary هنا قيمتها Tuple عشان عايز أحتفظ بحاجتين مرتبطين.

### How fast is fast enough?

افرض عندي 5 عناصر وبعمل بحث واحد. تكلفة بناء Index في الذاكرة ممكن متستاهلش. إنما لو عندي مليون قراءة وكل قراءة محتاجة أدور على كود برج، المرور على قائمة الأبراج كلها كل مرة بيتراكم. متوسط O(1) للـDictionary معناه إن عدد الخطوات المتوقعة للبحث مش بيكبر بنفس نسبة عدد المفاتيح في الظروف العادية. ده مش وعد إن كل Lookup هياخد نفس عدد الميكروثواني.

لو المفاتيح مترتبة أصلًا ومش عايز أخصص Dictionary تانية، Binary Search بيشيل تقريبًا نص مساحة البحث كل مرة. في 1024 عنصر، حوالي عشر تقسيمات يخلوك عند عنصر واحد. بس لو بتدور عن طريق قراءة ملف مضغوط بالتتابع ومش عارف تقفز للنص بسهولة، افتراض الوصول السريع لأي Index مش متحقق. هنا شكل التخزين نفسه جزء من الحل.

## Choose the lookup

تخيل 100 ألف Order وكل مرة عايز تعرف العميل تابع لأنهي مدينة من 10 آلاف Customer. لو هتلف على كل العملاء لكل طلب، أسوأ حالة مليار مقارنة. بدل كده ابني dict مرة وخلي customer_id هو الـKey.

القراءة الأولى بتكلفك مرور على العملاء، وبعدها عندك تقريبًا Lookup لكل Order. لو عندي 2 Customer بنفس الـID وآخر مدينة مختلفة، بناء dict عادي هيكتب فوق أول قيمة. عشان كده بفحص الـDuplicates قبل التحويل وبقرر أرفض ولا أختار أحدث نسخة.

الـset بتجاوب «شفته قبل كده؟» لكن مش هتقولك شفته كام مرة. للعد استخدم Counter. لو محتاج أتابع Queue طلبات داخلة بالترتيب، deque مع popleft أوفر من حذف أول عنصر في list ونقل الباقي كل مرة.

### Worked example

في [101,102,101] خزّن كل ID بعد فحصه في seen. لما تشوف 101 تاني سجّله كنسخة. تحويل القائمة كلها لـset من البداية هيخفي مكان التكرار. الـStack آخر داخل أول خارج والـQueue العكس.

### Lab files

[practice.py](practice.py)

```python
seen = set()
for key in [101,102,101]:
    if key in seen:
        print('duplicate',key)
    seen.add(key)
assert len(seen)==2
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
duplicate 101
```

### Follow the code

[trace.py](trace.py)

```python
from collections import Counter
ids = [101, 102, 101, 105, 102]
counts = Counter(ids)
print(list(counts))
print([key for key,n in counts.items() if n>1])
print(counts[999])
```

#### Output

```text
[101, 102, 105]
[101, 102]
0
```

الـCounter بيرجع صفر لمفتاح مش موجود. في dict عادي محتاج تستخدم get لو مش عايز KeyError.

### Try it yourself

رجّع أول ظهور لكل ID بنفس ترتيب [3,1,3,2,1] واعرض المكرر مرة واحدة.

<details>
<summary>Show walkthrough</summary>

احتفظ بقائمة للترتيب وset للعضوية وset للتكرار. الترتيب [3,1,2] والمكرر {1,3}.

جرّب الكود مستقلًا.

```python
seen, repeated, first = set(), set(), []
for key in [3,1,3,2,1]:
    if key in seen:
        repeated.add(key)
    else:
        first.append(key)
        seen.add(key)
print(first, sorted(repeated))
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 03](../../Quizzes/03.md) · [Module assignment · 02](../../Assignments/02.md)

[← 09](../../Lectures/09-conditions-and-loops/README.md) · [All sessions](../../README.md) · [11 →](../../Lectures/11-functions-and-errors/README.md)
