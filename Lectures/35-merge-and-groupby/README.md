# 35 · Merge and GroupBy

Advanced Python　/　[← 34](../../Lectures/34-cleaning-with-pandas/README.md) · [All sessions](../../README.md) · [36 →](../../Lectures/36-generators-and-files/README.md)

## إزاي أخلي Pandas ينبهني لما الربط يضاعف الطلبات؟

merge بيربط على مفاتيح، join غالبًا مناسب للIndex، وconcat بيضم بمحور. لو كل طلب له عميل واحد استخدم validate='many_to_one'. indicator بيضيف مصدر المطابقة. groupby ثم agg بيحدد شكل الملخص.

## Check both sides of a merge

عندك Table فيها 3 عمليات دفع وTable تانية فيها عملاء. من الطبيعي إن رقم العميل يتكرر في المدفوعات، ومفروض يبقى مرة واحدة في جدول العميل الحالي. لما أسأل «الـID فريد؟» لازم أحدد بتكلم عن أنهي ناحية. لو عملت Unique على customer_id في المدفوعات عشان تتخلص من التكرار هتمسح مشتريات سليمة.

المثال ده فيه غلطة من النوع اللي ممكن تعدّي من أول اختبار. الـReference مفيهاش تكرار، لكن ناقصها عميل 2. جربه وبعدها غيّر نوع الربط من left لـinner.

```python
import pandas as pd

p = pd.DataFrame({"order":[101,102,105], "customer":[1,2,1],
                  "amount":[120,80,80]})
c = pd.DataFrame({"customer":[1,3], "city":["Cairo","Giza"]})
out = p.merge(c, on="customer", how="left",
              validate="many_to_one", indicator=True)
print(out[["order","customer","city","_merge"]])
print(out.groupby("city", dropna=False)["amount"].sum())
```

الـvalidate عدّى لأن مفيش اتنين لنفس العميل في c. الـindicator ورّاك إن 102 جاي من الشمال بس. لو استخدمت inner من الأول، كل الـRows المتبقية هتبقى both فلو اختبرت حالة الـindicator على الناتج بس هتفتكر إن التغطية ممتازة. هنا مهم تقارن الـOrder IDs قبل وبعد، وتختار نوع الـMerge على حسب إيه اللي لازم تحافظ عليه.

### Missing in which direction?

امسك مرجع العملاء اللي فوق. فيه 3 من الجيزة ملوش أي مدفوعات. هدف تقرير «كل الإيراد حسب المدن» محتاجني أحتفظ بالـ80 اللي ملهمش مدينة لحد ما أصلح المرجع. هدف «كل العملاء اللي مدفعوش» محتاجني أشوف 3. لو محتاج أراجع الناحيتين مع بعض، استخدم outer وبعدها قارن left_only وright_only. متحوّلش المبلغ المفقود في صف عميل ملوش طلب لصفر قبل ما تميّزه عن طلب حقيقي ناقص مبلغ.

لو واجهتك رسالة MergeError بعد إضافة نسخة تانية لعميل 1، دي فرصة تعرف جدول العملاء تاريخي ولا المفروض يكون current فقط. لو تاريخي، فلتر النسخة المناسبة بتاريخ الـOrder. إزالة أي نسخة بطريقة عشوائية ممكن تربط طلب قديم بمحافظة جديدة.

## Audit a merge

قبل merge بكتب الـRelationship على جنب. الطلبات many والعميل one. لو المرجع فيه نسختين للعميل 1، الـOrder 101 هيتكرر مرتين وكذلك 105. عدد المدفوع هيطلع 5 بدل 3 والمجموع هيزيد بقيمة طلبات العميل كلها.

الـvalidate بيوقف الربط لو ناحية الـone مش فريدة. لكن لو عميل ناقص مش مكرر، الاختبار ده ممكن ينجح. عشان كده بنستخدم indicator=True ونعد left_only بعد left merge. لو عايز تعرف العملاء اللي معندهمش طلب استخدم outer أو ابدأ من العملاء.

في groupby فرّق بين size اللي بتعد الـRows وcount اللي بتعد القيم المتاحة للعمود. متعملش drop_duplicates على مبلغ البيع عشان تعالج تكرار حصل من Reference. هتحذف طلبات سليمة بنفس المبلغ.

### Worked example

على ملف الطلبات فلتر paid واربط المدن. القاهرة 200 والجيزة 80. لو عميل مفقود، left join يحافظ على الطلب لكن groupby الافتراضي بيسقط مجموعة المفتاح الناقص، راجع dropna=False.

### Lab files

[practice.py](practice.py) · [walkthrough.ipynb](walkthrough.ipynb)

```python
from pathlib import Path
data = Path(__file__).resolve().parents[2] / 'data'
import pandas as pd
df = pd.read_csv(data / 'orders.csv', dtype={'amount': 'Int64'})
cities = pd.read_csv(data/'customers.csv').rename(columns={'id':'customer_id'})
joined = df.loc[df.status.eq('paid')].merge(cities, on='customer_id',
    how='left', validate='many_to_one', indicator=True)
assert joined['_merge'].eq('both').all()
totals = joined.groupby('city',dropna=False).amount.sum()
print(totals)
assert totals.to_dict()=={'Cairo':200,'Giza':80}
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
city
Cairo    200
Giza      80
Name: amount, dtype: Int64
```

### Follow the code

[trace.py](trace.py)

```python
import pandas as pd
sales = pd.DataFrame({'id':[1,2,1],'amount':[120,80,80]})
c = pd.DataFrame({'id':[1],'city':['Cairo']})
j=sales.merge(c,on='id',how='left',indicator=True,validate='many_to_one')
print(j.to_string(index=False))
print(j.groupby('city').amount.sum().sum())
print(j.groupby('city',dropna=False).amount.sum().sum())
```

#### Output

```text
id  amount  city    _merge
  1     120 Cairo      both
  2      80   NaN left_only
  1      80 Cairo      both
200
280
```

الـMerge نجح. الـ80 اختفوا في الـGroupBy الأول لأن مدينة العميل 2 ناقصة.

### Try it yourself

ضيف عميل 1 مرة تانية لنفس المرجع وتوقع إجمالي الربط غير المحمي.

<details>
<summary>Show walkthrough</summary>

مدفوع العميل 200 هيتكرر فيبقى 480. validate يوقف الدمج. افحص سبب تكرار المرجع قبل اختيار أي صف.

ضيف السطور دي في آخر practice.py.

```python
duplicate = pd.concat([cities,cities.loc[cities.customer_id.eq(1)]])
unsafe = df.loc[df.status.eq('paid')].merge(duplicate,on='customer_id')
assert unsafe.amount.sum()==480
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 09](../../Quizzes/09.md) · [Module assignment · 06](../../Assignments/06.md)

[← 34](../../Lectures/34-cleaning-with-pandas/README.md) · [All sessions](../../README.md) · [36 →](../../Lectures/36-generators-and-files/README.md)
