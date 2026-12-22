# 33 · Pandas Inspection

Advanced Python　/　[← 32](../../Lectures/32-broadcasting-and-statistics/README.md) · [All sessions](../../README.md) · [34 →](../../Lectures/34-cleaning-with-pandas/README.md)

## أول ما أفتح CSV أبص على إيه قبل التنضيف؟

Series عمود بقيم وIndex، وDataFrame جدول. اقرأ عينة بـhead وراجع info وdtypes ونسب النقص والتكرار على المفتاح. loc بتختار بالتسمية أو شرط وiloc بالموقع.

### مثال

ملفنا 5 صفوف و5 أعمدة. amount ناقص مرة وid فريد. اختار dtype نصي للكود لو فيه أصفار بادئة. افحص isna قبل ما تعوّض أي حاجة.

### ملفات التطبيق

[practice.py](practice.py)

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على بيانات التدريب.

```text
id  customer_id  amount     status         day
0  101            1     120       paid  2026-01-01
1  102            2      80       paid  2026-01-01
2  103            1      40  cancelled  2026-01-02
3  104            3    <NA>    pending  2026-01-02
4  105            1      80       paid  2026-01-03
id             0.0
customer_id    0.0
amount         0.2
status         0.0
day            0.0
dtype: float64
```

### جرّب بنفسك

اطلع نسبة نقص كل عمود واعرض معرّفات المبالغ الناقصة فقط.

[Quiz 33](../../Quizzes/33.md) · [Assignment 33](../../Assignments/33.md) · [Lab setup](../../START.md)

[← 32](../../Lectures/32-broadcasting-and-statistics/README.md) · [All sessions](../../README.md) · [34 →](../../Lectures/34-cleaning-with-pandas/README.md)
