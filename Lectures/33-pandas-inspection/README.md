# 33 · Pandas Inspection

Advanced Python　/　[← 32](../../Lectures/32-broadcasting-and-statistics/README.md) · [All sessions](../../README.md) · [34 →](../../Lectures/34-cleaning-with-pandas/README.md)

## أول ما أفتح CSV أبص على إيه قبل التنضيف؟

Series عمود بقيم وIndex، وDataFrame Table. اقرأ عينة بـhead وراجع info وdtypes ونسب النقص والتكرار على المفتاح. loc بتختار بالتسمية أو شرط وiloc بالموقع.

## Inspect a table before you trust it

افترض إن المصدر بعتلك ملف حوالي 200 ألف Row. أول خمس سطور شكلهم مظبوط. هل تبدأ الـCleaning؟ أنا الأول ببني Profile أقدر أرجعله بعد التغييرات. هسجل عدد السطور، أسماء الأعمدة، الأنواع، القيم الفريدة لو عددها صغير، وعدد المفقود. هبدأ بالـID والـStatus والـAmount لأن أخطاء التلاتة دول ليها تأثير مباشر على الإيراد.

```python
from io import StringIO
import pandas as pd
sample = StringIO("""id,area,amount,status
101,001,120,paid
102,002,80,paid
102,002,80,PAID
104,003,,pending
105,001,0,paid
""")
df = pd.read_csv(sample, dtype={"area": "string", "amount": "Int64"})
print(df.dtypes)
print(df["status"].value_counts(dropna=False))
print(df.loc[df["id"].duplicated(keep=False)])
```

انتبه إن area اتقرت نص من البداية. لو انتظرت لحد ما تتقرا 1 و2 و3 وبعدين عملت astype(str) هتلاقي الأصفار راحت. النوع Int64 بحرف كبير بيسمح إن العمود يبقى أرقام صحيحة ومعاها قيمة مفقودة. لو فلترت amount == 0 هتشوف 105، إنما isna هترجع 104. في التقرير الفرق بينهم معناه هل العميل خد منتج مجاني ولا لسه مفيش معلومة.

### Count duplicates at the right level

الصفين 102 مختلفين في حالة الأحرف. لو عملت duplicated على الصف كله مش هتلاقيهم مطابقين. لو العقد بيقول Order ID يظهر مرة واحدة يبقى لازم تفحص التكرار على id. جرب keep=False بدل الافتراضي عشان تشوف النسختين وتراجعهم مع بعض، خصوصًا لو الملف فيه عشرات الأعمدة.

لو الفريق قال إن الملف ده Change Log مش Snapshot، القاعدة نفسها اتغيرت. تكرار رقم الطلب ممكن يبقى طبيعي. ساعتها اسأل عن توقيت التغيير أو رقم النسخة واجمعهم مع الـID. متشغلش Drop Duplicates قبل ما تتأكد من معنى الـRow.

فكّر كمان في التوزيع. لو الـProfile الطبيعي للحالات فيه paid وcancelled وpending، ظهور PAID ممكن يفسّر انخفاض مفاجئ في المدفوع حتى لو الـData كاملة. الـProfile الأولاني ده دليل مهم، حفظه قبل التنظيف بيخليك تثبت إيه اللي اتغير.

## Inspect the imported data

قبل أي Cleaning بكتب توقعاتي. الملف المفروض صف لكل Order و5 أعمدة والـID فريد، والـAmount ممكن ينقص في pending. الـhead بتوريني شكل بس، متقدرش تثبت إن آخر الملف سليم.

ابدأ بـshape وcolumns وبعدها info. لو Amount اتقرا object بص على عينات القيم المختلفة قبل التحويل. في ملفنا بنطلب Int64 بحرف I كبير عشان يمثل أعداد صحيحة ومعاها قيمة ناقصة. رقم الفرع لو بيبدأ بصفر اقرأه string من الأول.

بعد فلترة المدفوع الـIndex ممكن يبقى 0 و1 و4. iloc[2] هيجيب تالت صف في النتيجة لكن loc[2] بيدور على Label 2 وممكن يفشل. لو عملت reset_index اتأكد إنك لسه محتفظ بـid الأصلي للمراجعة.

### Worked example

ملفنا 5 صفوف و5 أعمدة. amount ناقص مرة وid فريد. اختار dtype نصي للكود لو فيه أصفار بادئة. افحص isna قبل ما تعوّض أي حاجة.

### Lab files

[practice.py](practice.py)

```python
from pathlib import Path
data = Path(__file__).resolve().parents[2] / 'data'
import pandas as pd
df = pd.read_csv(data / 'orders.csv', dtype={'amount': 'Int64'})
print(df.head())
print(df.isna().mean())
assert df.id.is_unique and df.shape==(5,5)
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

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

### Follow the code

[trace.py](trace.py)

```python
import pandas as pd
df = pd.DataFrame({'id':[101,102,105]},index=[0,1,4])
print(df.iloc[2]['id'])
print(df.loc[4,'id'])
print(2 in df.index)
```

#### Output

```text
105
105
False
```

تالت صف موجود لكن Label رقم 2 مش موجود. جرّب بعد reset_index(drop=True).

### Try it yourself

اطلع نسبة نقص كل عمود واعرض معرّفات المبالغ الناقصة فقط.

<details>
<summary>Show walkthrough</summary>

df.isna().mean() يعطي 0.2 للمبلغ وصفر للباقي. df.loc[df.amount.isna(),'id'] يعرض 104.

ضيف السطور دي في آخر practice.py.

```python
print(df.isna().mean())
print(df.loc[df.amount.isna(),'id'].tolist())
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 08](../../Quizzes/08.md) · [Module assignment · 06](../../Assignments/06.md)

[← 32](../../Lectures/32-broadcasting-and-statistics/README.md) · [All sessions](../../README.md) · [34 →](../../Lectures/34-cleaning-with-pandas/README.md)
