# 35 · Merge and GroupBy

Advanced Python　/　[← 34](../../Lectures/34-cleaning-with-pandas/README.md) · [All sessions](../../README.md) · [36 →](../../Lectures/36-generators-and-files/README.md)

## إزاي أخلي Pandas ينبهني لما الربط يضاعف الطلبات؟

merge بيربط على مفاتيح، join غالبًا مناسب للIndex، وconcat بيضم بمحور. لو كل طلب له عميل واحد استخدم validate='many_to_one'. indicator بيضيف مصدر المطابقة. groupby ثم agg بيحدد شكل الملخص.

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
