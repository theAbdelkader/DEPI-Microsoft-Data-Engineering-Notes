# 35 · Merge and GroupBy

Advanced Python　/　[← 34](../../Lectures/34-cleaning-with-pandas/README.md) · [All sessions](../../README.md) · [36 →](../../Lectures/36-generators-and-files/README.md)

## إزاي أخلي Pandas ينبهني لما الربط يضاعف الطلبات؟

merge بيربط على مفاتيح، join غالبًا مناسب للفهرس، وconcat بيضم بمحور. لو كل طلب له عميل واحد استخدم validate='many_to_one'. indicator بيضيف مصدر المطابقة. groupby ثم agg بيحدد شكل الملخص.

### مثال

على ملف الطلبات فلتر paid واربط المدن. القاهرة 200 والجيزة 80. لو عميل مفقود، left join يحافظ على الطلب لكن groupby الافتراضي بيسقط مجموعة المفتاح الناقص، راجع dropna=False.

### ملفات التطبيق

[practice.py](practice.py) · [walkthrough.ipynb](walkthrough.ipynb)

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على بيانات التدريب.

```text
city
Cairo    200
Giza      80
Name: amount, dtype: Int64
```

### جرّب بنفسك

ضيف عميل 1 مرة تانية لنفس المرجع وتوقع إجمالي الربط غير المحمي.

[Quiz 35](../../Quizzes/35.md) · [Assignment 35](../../Assignments/35.md) · [Lab setup](../../START.md)

[← 34](../../Lectures/34-cleaning-with-pandas/README.md) · [All sessions](../../README.md) · [36 →](../../Lectures/36-generators-and-files/README.md)
