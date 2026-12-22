# 10 · Collections and Complexity

Programming Essentials　/　[← 09](../../Lectures/09-conditions-and-loops/README.md) · [All sessions](../../README.md) · [11 →](../../Lectures/11-functions-and-errors/README.md)

## أعرف إزاي إن الـID اتكرر من غير ما ألف على كل اللي فات؟

List مرتبة وتسمح بالتكرار، tuple ثابتة البنية، set للقيم الفريدة، dict بيربط مفتاح بقيمة. البحث في list خطي O(n) وفي set متوسطه O(1) مقابل ذاكرة إضافية.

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
