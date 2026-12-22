# 34 · Cleaning with Pandas

Advanced Python　/　[← 33](../../Lectures/33-pandas-inspection/README.md) · [All sessions](../../README.md) · [35 →](../../Lectures/35-merge-and-groupby/README.md)

## أشيل الـDuplicates قبل ما أوحد شكل المعرفات؟

باحتفظ بنسخة raw وبعمل strip للنصوص وتوحيد حالة الحروف لو المعنى يسمح. to_numeric مع errors='coerce' بيحوّل التالف لناقص، فبسجل الـRows اللي كانت موجودة وفشل تحويلها. التكرار بيتقاس على مفتاح واضح.

## Keep a reason for every rejected row

لما حد يقوللي «نضّف الملف ده» أول حاجة بعملها أحدد شكل الخرج. عندي Dataset مقبولة تروح للحساب، وعندي سجل بالمشاكل أقدر أبعته لصاحب المصدر. لو كل اللي طلع ملف أصغر بعدد 200 صف مش هعرف أقول الـ200 دول راحوا فين، ولو الـBusiness رجع صححهم مش هعرف أوصلهم بالأصل.

مثال بسيط. المصدر متفق معايا على مبالغ بالجنيه، من غير فواصل آلاف، وصفر مسموح. عندي نص فاضي وكتابة غلط ومبلغ بالسالب. لو عملت to_numeric مع errors='coerce' وبعدين fillna(0) علطول، تلات حالات مختلفة هيبانوا زي طلب مجاني.

```python
import pandas as pd
df = pd.DataFrame({"raw": [" 15 ", "bad", "", "0", "-3", None]})
text = df.raw.astype("string").str.strip()
missing = text.isna() | text.eq("")
df["amount"] = pd.to_numeric(text, errors="coerce")
df["reason"] = "accepted"
df.loc[missing, "reason"] = "missing"
df.loc[~missing & df.amount.isna(), "reason"] = "invalid"
df.loc[df.amount.lt(0).fillna(False), "reason"] = "negative"
print(df.to_string(index=False))
```

المقبول هنا 15 و0. الناقص مرتين، مرة نص فاضي ومرة None. التالف bad والسالب -3. كل صف خد قرار واحد. لو -3 في الملف ده معناها Refund صحيح يبقى القاعدة لازم تتغير. اسأل صاحب المصدر فين نوع العملية قبل ما تعمم إن أي سالب غلط.

### Test the second pass

افصل الخطوات اللي المفروض تسيب النتيجة ثابتة لما تتكرر. إزالة المسافات مرتين بتدي نفس القيمة. قسمة مبلغ بالقروش على 100 مرتين هتصغّره تاني. لو سميت العمودين amount_piasters وamount_egp هتقلل فرصة إن حد يطبق التحويل على الناتج بدل الخام.

في نهاية التمرين حافظ على رقم الـRow الأصلي واسم الملف. لو هتبعت تقرير الأخطاء، اختار أقل fields كفاية للتصحيح. كفاية أوقات تبعت معرّف السطر، اسم الحقل والسبب، بدل ما تبعت نسخة من سجل كامل فيه بيانات عميل.

## Preserve evidence

الهدف من الـCleaning إني أقدر أشرح كل تغيير حصل. احتفظ بـraw_amount ومكان الصف، واعمل cleaned_amount منفصل. لو عدلت الـColumn فوق نفسه، بعد شوية مش هتعرف هل القيمة كانت فاضية ولا كان فيها نص فشل يتحول.

لو القيم '1,200' و'1,20'، شيل الفاصلة من الاتنين وخلاص؟ لأ. الأولى ممكن تكون ألف ومتين والتانية 1.20 حسب البلد. لازم تعرف الـLocale أو تعزل الصيغة الغامضة. نجاح التحويل مش إثبات لصحة الرقم.

قبل إزالة التكرار، اتفق لو نفس الـID بتاريخ تحديث مختلف مين يكسب. لو نسختين بنفس التوقيت وقيم مختلفة، خلي فيه tie-breaker موثوق أو ابعتهم للمراجعة. اختيار آخر سطر من ملف ترتيب صفوفه عشوائي يخلي التشغيل غير ثابت.

### Worked example

المعرفان « A » و«A» ممكن يبقوا صف واحد بعد التنظيف. لو فيه نسختين مختلفتين، رتّب بـupdated_at ومعرّف حاسم قبل drop_duplicates. متفترضش إن آخر صف في الملف أحدث.

### Lab files

[practice.py](practice.py)

```python
import pandas as pd
raw = pd.Series(['15','bad',' ','0']).str.strip()
values = pd.to_numeric(raw, errors='coerce')
print(pd.DataFrame({'raw':raw,'value':values,'invalid':values.isna() & raw.ne('')}))
assert values.dropna().tolist()==[15,0]
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
raw  value  invalid
0   15   15.0    False
1  bad    NaN     True
2         NaN    False
3    0    0.0    False
```

### Follow the code

[trace.py](trace.py)

```python
import pandas as pd
df = pd.DataFrame({'id':[' A','B','A'],'version':[1,1,2],'amt':[10,30,12]})
df['id']=df.id.str.strip()
print(df.duplicated('id',keep=False).tolist())
print(df.sort_values('version').drop_duplicates('id',keep='last').to_string(index=False))
```

#### Output

```text
[True, False, True]
id  version  amt
 B        1   30
 A        2   12
```

راجع تفرّد (id,version) الأول. في الـFixture دي كل إصدار واضح.

### Try it yourself

افصل النصوص 15 وbad وفراغ و0 لرقم صحيح أو سبب رفض.

<details>
<summary>Show walkthrough</summary>

بعد strip صنّف الفراغ missing وbad invalid. احتفظ بـ15 و0. عدد المقبول والمرفوض لازم يساوي 4.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 08](../../Quizzes/08.md) · [Module assignment · 06](../../Assignments/06.md)

[← 33](../../Lectures/33-pandas-inspection/README.md) · [All sessions](../../README.md) · [35 →](../../Lectures/35-merge-and-groupby/README.md)
