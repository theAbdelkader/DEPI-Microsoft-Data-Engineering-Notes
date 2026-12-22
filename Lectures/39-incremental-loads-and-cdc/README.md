# 39 · Incremental Loads and CDC

Data Pipelines　/　[← 38](../../Lectures/38-etl-and-elt/README.md) · [All sessions](../../README.md) · [40 →](../../Lectures/40-validation-and-reconciliation/README.md)

## إزاي أسحب الجديد من غير ما أفوّت صفين ليهم نفس التوقيت؟

Full Load بيقرأ النطاق كله. Incremental بيحدد التغيير بعد نقطة محفوظة High Watermark. CDC بيلتقط تغييرات زي insert وupdate وdelete. Append بيزوّد، Overwrite بيستبدل نطاق، وMerge بيوفّق حسب المفتاح.

## Rebuild a day from checkpoints

افترض إن الـPipeline بدأت 08:00 وقررت تسحب لحد 09:00. عشان الساعة اللي بعدها متاخدش آخر صف مرتين، هنتعامل مع النطاق كبداية داخلة ونهاية برا. أي تحديث في 09:00 بالمللي يتساب للدفعة اللي بعدها. جوه نفس الساعة هنقرأ على صفحات بترتيب الوقت ثم الـID.

```sql
-- Example source with a timestamp column, separate from orders.csv
SELECT id, updated_at, amount
FROM source_orders
WHERE updated_at < '2026-01-01 09:00:00'
  AND (updated_at > '2026-01-01 08:15:00'
       OR (updated_at = '2026-01-01 08:15:00' AND id > 42))
ORDER BY updated_at, id
LIMIT 2;
```

آخر صف اتحفظ 08:15 برقم 42. عندنا صف 43 في نفس الدقيقة ونفس الثانية، وصف 7 الساعة 08:16، وصف 2 عند 09:00. أول صفحة هترجع 43 وبعده 7. لو احتفظت بأكبر ID شفته وهو 43 مع أكبر وقت 08:16 هتكون اخترعت زوج مش موجود، وممكن تضيع 8 لو فيه كمان تحديث 08:16. احتفظ بالزوج الفعلي من آخر Row مرتبة.

### Two separate pieces of progress

فيه فرق بين Cursor بيقول أنا وصلت لفين جوه الصفحات، وWatermark معتمد بيقول آخر نطاق اتنشر بالكامل. ممكن أكون خلصت كل الـPages ولسه اختبار المفاتيح فاشل. لو خزنت نهاية النطاق على إنها نجاح، الدفعة الجاية هتبدأ بعد بيانات لسه المستخدم مشافهاش. اكتب حالة التشغيل ونقطة القراءة والنقطة المعتمدة كل واحدة بمعناها.

### Three things a timestamp can miss

أول مشكلة وقت المصدر اتكتب قبل ما الـTransaction تعمل Commit ووصل ليك بعد ما قفلت النطاق. تاني مشكلة حد رجّع ملف قديم بتوقيت قديم. تالت مشكلة Hard Delete شال الصف بالكامل. أول اتنين ممكن تقلل خطرهم بإعادة نافذة سابقة ودمج آمن بشرط إن التأخير محدود. التالتة محتاجة علامة حذف أو سجل تغييرات أو مقارنة مفاتيح كاملة.

وعشان تختبر Incremental Load بجد، اعمل Full Load مرجعي لنفس لحظة القطع على عينة صغيرة. قارن النتيجتين بعد إضافة وتعديل وحذف وإعادة تشغيل. المقارنة على يوم مفيهوش أي تغيير مش هتكشف معظم العيوب دي.

## Checkpoint walkthrough

افرض كل صفحة فيها طلبين. عندي 101 و102 و105 بنفس توقيت 10:00. لو بعد أول صفحة خزنت 10:00 واستخدمت updated_at أكبر منه، هفقد 105. لو استخدمت أكبر من أو يساوي من غير Cursor إضافي ممكن أعيد أول صفحة للأبد.

الـCursor يبقى وقت ومعاه ID. أختار وقت أكبر أو نفس الوقت ومعاه ID أكبر. لازم ORDER BY بنفس ترتيب المقارنة. خد حد أعلى ثابت في بداية التشغيل لو المصدر بيسمح، عشان الـData اللي بتدخل وإنت شغال متحركش نهاية الدفعة باستمرار.

لو نفس الطلب بيتعدل كذا مرة في نفس الثانية ومفيش رقم إصدار، الـPair ده مش مميز لكل تغيير. لو محتاج تاريخ كل تعديل لازم Change Log بتسلسل واضح. لو آخر حالة بس تكفي، إعادة قراءة نافذة سابقة وMerge محسوب ممكن تنفع ضمن حد التأخير.

### Worked example

لو آخر زوج (10:00,102) اقرأ كل وقت أحدث أو نفس الوقت وid أكبر، بترتيب ثابت. ثبّت الحد بعد نجاح التحميل. التعديلات المتأخرة بتوقيت قديم تحتاج overlap مع إزالة التكرار أو سجل تغييرات.

```mermaid
flowchart TD
    A[Read checkpoint] --> B[Read changes]
    B --> C[Merge]
    C --> D{Checks pass?}
    D -->|Yes| E[Advance checkpoint]
    D -->|No| F[Keep checkpoint and investigate]
```

### Lab files

[practice.py](practice.py)

```python
last = ('10:00',102)
batch = [('10:01',99),('10:00',101),('10:00',105)]
pending = sorted(k for k in batch if k > last)
print(pending)
assert [k[1] for k in pending]==[105,99]
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
[('10:00', 105), ('10:01', 99)]
```

### Follow the code

[trace.py](trace.py)

```python
events = [('10:00',101),('10:00',102),('10:00',105),('10:01',99)]
cursor = events[1]
print('time only', [e for e in events if e[0]>cursor[0]])
print('pair', [e for e in events if e>cursor])
```

#### Output

```text
time only [('10:01', 99)]
pair [('10:00', 105), ('10:01', 99)]
```

المقارنة بين الـTuples بتبدأ بالتوقيت وبعد التعادل تقارن الـID. هنا كل التوقيتات في يوم واحد وبنفس الصيغة.

### Try it yourself

النقطة (10:00,102) والـRows (10:00,101) و(10:00,105) و(10:01,99). اختار الدفعة التالية.

<details>
<summary>Show walkthrough</summary>

خد 105 ثم 99 وثبت (10:01,99) بعد نجاح الكتابة. لو 101 وصل متأخر اختبر نافذة تداخل.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 10](../../Quizzes/10.md) · [Module assignment · 07](../../Assignments/07.md)

[← 38](../../Lectures/38-etl-and-elt/README.md) · [All sessions](../../README.md) · [40 →](../../Lectures/40-validation-and-reconciliation/README.md)
