# 39 · Incremental Loads and CDC

Data Pipelines　/　[← 38](../../Lectures/38-etl-and-elt/README.md) · [All sessions](../../README.md) · [40 →](../../Lectures/40-validation-and-reconciliation/README.md)

## إزاي أسحب الجديد من غير ما أفوّت صفين ليهم نفس التوقيت؟

Full Load بيقرأ النطاق كله. Incremental بيحدد التغيير بعد نقطة محفوظة High Watermark. CDC بيلتقط تغييرات زي insert وupdate وdelete. Append بيزوّد، Overwrite بيستبدل نطاق، وMerge بيوفّق حسب المفتاح.

## Checkpoint walkthrough

افرض كل صفحة فيها طلبين. عندي 101 و102 و105 بنفس توقيت 10:00. لو بعد أول صفحة خزنت 10:00 واستخدمت updated_at أكبر منه، هفقد 105. لو استخدمت أكبر من أو يساوي من غير Cursor إضافي ممكن أعيد أول صفحتين للأبد.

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
