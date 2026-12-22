# 13 · REST APIs and JSON

Programming Essentials　/　[← 12](../../Lectures/12-classes-and-objects/README.md) · [All sessions](../../README.md) · [14 →](../../Lectures/14-relational-design/README.md)

## الـAPI رجّع 200، هل كده عندي كل الطلبات؟

GET للقراءة وPOST غالبًا لإنشاء مورد. كود 200 نجاح الطلب الحالي. JSON بيمثل objects وarrays. الـPagination بتقسم النتيجة لصفحات، وكل صفحة ممكن تديك cursor للتالية.

## From nested JSON to rows

أول مرة تفتح Response من API ممكن تستغرب ليه مش عارف تحطه في Table على طول. الـOrder جواه Customer وجواه Array فيها Items. قبل أي كود لازم تقرر هتطلع صف لكل Order ولا لكل Item. القرار ده هو اللي هيحدد إيه اللي هيتكرر، وإيه اللي ممكن يختفي لو Array فاضية.

```python
payload = {"data": [
    {"id": 10, "customer": {"id": 7}, "items": [{"sku": "A"}, {"sku": "B"}]},
    {"id": 11, "customer": {"id": 8}, "items": []}
]}
orders, lines = [], []
for order in payload["data"]:
    orders.append((order["id"], order["customer"]["id"]))
    for line_no, item in enumerate(order["items"], 1):
        lines.append((order["id"], line_no, item["sku"]))
print(orders)
print(lines)
```

هتلاقي orders فيها (10,7) و(11,8). أما lines ففيها (10,1,A) و(10,2,B). عدد الصفوف في الاتنين 2. لو راجعت العدد بس هتفتكر إن كل طلب ليه منتج واحد. بص على توزيع المفاتيح عشان تعرف إن 11 موجود في أول نتيجة بس. لو كنت بتبني orders من جوه الحلقة الداخلية كان هيختفي خالص.

### Missing and empty

الـArray الفاضية معناها إن المصدر صرّح إن مفيش عناصر حسب تعريفه. غياب المفتاح items ممكن معناه إنك طلبت ملخص ومحتاج Endpoint للتفاصيل. لو كتبت `order.get("items", [])` من غير ما تعرف العقد، الاتنين هيتفسروا بنفس الطريقة. اقرأ مثال ناجح ومثال ناقص قبل ما تختار Default.

رقم السطر اللي عملناه بـenumerate مناسب للتوضيح. في API حقيقي المصدر ممكن يرجّع المنتجات بترتيب مختلف في المرة التانية. لو هتستخدم line_no كهوية للتحديث، اتأكد إن الترتيب ثابت أو استخدم item_id من المصدر. الحالة دي بتبان لما منتجين يبدّلوا أماكنهم والـPipeline تعتبر إن سعر كل واحد فيهم اتغير.

لو عايز تبني اختبار قبل ما توصل بالخدمة، احفظ Payload صناعية تانية فيها عميل مفقود. شغّل نفس الكود وشوف الـKeyError ظهر فين. اكتب قرار واضح هل هتعزل الـOrder كله ولا هتسمح بمفتاح مؤقت وتعمل تصحيح لاحق.

## Read every page

لما بعمل GET على endpoint للطلبات، الـResponse ممكن يبقى Object فيه data عبارة عن Array وnext عبارة عن Token. أنا بمشي على data وبعدها أبعت الـToken زي ما وصلني. مش لازم يبقى رقم صفحة أو ينفع أزوده بإيدي.

خلّي بالك من offset مع مصدر بيتغير. جبت A وB من A,B,C,D. لو A اتمسح قبل ما تقرأ تاني، التخطي بمقدار 2 هيبدأ من D. كده C ضاع. لو المصدر بيدعم Cursor مبني على ترتيب ثابت استخدمه، واسأل هل بيضمن Snapshot واحدة ولا لأ.

بخزن نقطة الاستكمال بعد حفظ الصفحة، وأراجع شكل الـJSON حتى مع HTTP 200. الـ404 محتاج مراجعة المورد، والـ429 محتاج تهدئة، والـ5xx ممكن يبقى مؤقت. لو POST أنشأ Order والرد ضاع، إعادة النداء من غير مفتاح يمنع التكرار ممكن تنشئ Order تاني.

### Worked example

استخرج customer.id من الكائن المتداخل، واحتفظ بـorder_id قبل تفكيك items. تابع next لحد ما يختفي. لو رجع 429 احترم مهلة الخدمة، وحط حد للمحاولات.

### Lab files

[practice.py](practice.py)

```python
# Offline fixtures: no API key or external service.
pages = {1: {'ids':[1,2], 'next':2}, 2: {'ids':[2,3], 'next':None}}
cursor, visited, ids = 1, set(), set()
while cursor is not None:
    if cursor in visited:
        raise ValueError('cursor loop')
    visited.add(cursor)
    page = pages[cursor]
    ids.update(page['ids'])
    cursor = page['next']
print(sorted(ids))
assert len(ids)==3
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
[1, 2, 3]
```

### Follow the code

[trace.py](trace.py)

```python
pages = {'A':([1,2],'B'), 'B':([2,3],'B')}
cursor, seen, keys = 'A',set(),set()
while cursor is not None:
    if cursor in seen:
        print('incomplete: repeated cursor',cursor)
        break
    seen.add(cursor)
    rows,cursor = pages[cursor]
    print('duplicate',sorted(set(rows)&keys))
    keys.update(rows)
else:
    print('complete')
print(sorted(keys))
```

#### Output

```text
duplicate []
duplicate [2]
incomplete: repeated cursor B
[1, 2, 3]
```

الـelse هنا تابعة للـwhile. مش هتتنفذ لو خرجت بـbreak. غيّر المؤشر الأخير لـNone وشوف الفرق.

### Try it yourself

اختبر صفحات [1,2] و[2,3] ثم cursor بيرجع لنفسه.

<details>
<summary>Show walkthrough</summary>

احتفظ بمجموعتين للـIDs والـcursors. سجّل التكرار 2، والنتيجة الفريدة 1 و2 و3. أوقف الدورة عند تكرار المؤشر وعلّم الاستخراج غير مكتمل.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 03](../../Quizzes/03.md) · [Module assignment · 02](../../Assignments/02.md)

[← 12](../../Lectures/12-classes-and-objects/README.md) · [All sessions](../../README.md) · [14 →](../../Lectures/14-relational-design/README.md)
