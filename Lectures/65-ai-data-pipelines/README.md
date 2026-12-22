# 65 · AI Data Pipelines

AI for Data Engineers　/　[← 64](../../Lectures/64-ai-and-machine-learning/README.md) · [All sessions](../../README.md) · [66 →](../../Lectures/66-responsible-ai-and-retrieval/README.md)

## هل Table تدريب النهارده ينفع يعيد نفس تجربة الشهر اللي فات؟

بثبّت نسخة المصدر ومنطق استخراج الـFeatures ووقت القطع وتقسيم التدريب والاختبار. Data Drift تغيير في توزيع المدخلات. Training-serving skew اختلاف تجهيز الخصائص بين التدريب والتشغيل.

## A feature needs two clocks

في تقرير شهري لما يوصلنا طلب قديم متأخر، طبيعي نصلّح الشهر اللي فات. في بناء Training Data عندنا سؤال مختلف. إحنا عايزين نرجع للحظة اتخاذ قرار ونحاكي المعلومات اللي كانت قدام النظام وقتها. لو رجّعنا التاريخ بأحدث معلومات متاحة النهارده، هنخلّي التجربة تعرف حاجات أكتر من اللي كانت متاحة وقت التشغيل الحقيقي.

تخيل عندنا قرارين لنفس العميل، واحد الساعة 10 وواحد الساعة 12. عندنا شراء 8 الصبح بـ50 سجلناه فورًا، وشراء 9 بـ20 وصلنا 11، وشراء الساعة 12 بـ80 وصلنا في نفس اللحظة. هنتفق إن الـFeature بتحسب اللي حصل واتسجل قبل لحظة القرار بشكل صارم.

| Decision time | Events strictly earlier | Actually available | Feature |
|---|---|---|---:|
| 10:00 | 50 + 20 | 50 | 50 |
| 11:00 | 50 + 20 | 50 | 50 |
| 12:00 | 50 + 20 | 50 + 20 | 70 |
| 13:00 | 50 + 20 + 80 | All three | 150 |

ليه الـ20 مش موجودة في قرار 11؟ لأننا قلنا strictly before. لو السيستم عنده ترتيب دقيق للأحداث داخل نفس الثانية وبينشر feature قبل التنبؤ، ممكن تختار قاعدة مختلفة. بس لازم نفس القاعدة تظهر في الـTraining والـServing. لو التوقيت بالدقيقة ومجرد تساوي الدقيقتين مش يضمن ترتيبهم، سجل المعلومة اللي تسمحلك تفصل بينهم أو اختار حد محافظ.

### Check feature parity

جيب 20 قرار قديم من الـLogs عندك ومبلغ الـFeature الحقيقي اللي راح للموديل لكل واحد. أعد بناء نفس الـFeature باستخدام الكود التحليلي وقارن على مستوى decision_id. لو كل الاختلافات في أول ساعتين من اليوم، راجع الـTimezone. لو كل الفرق عند ناس عملت Refund الأسبوع ده، راجع هل بتقرأ الحالات التاريخية ولا آخر حالة لكل Order.

لما التوزيع كله يتحرك عن الشهر اللي فات، متستعجلش وتقول إن الـModel محتاج تدريب جديد. شوف هل عدد القيم الصفرية زاد بسبب مصدر اتأخر أو حقل اتغير اسمه. مشكلة في الـPipeline ممكن تظهر في شكل Data Drift، وأول اختبار ليها هو سلامة البيانات قبل النموذج.

## Recreate a feature

عايز أحسب إنفاق العميل آخر 30 يوم قبل كل طلب. لو عملت GroupBy للعميل على الملف كله ورجعت ربطته بكل صف، أول Order هيشوف مشتريات المستقبل. عشان كده لازم تاريخ قطع مختلف لكل صف تدريب.

للطلب 105 يوم 3 يناير، أقرأ من بداية النافذة لحد قبل وقت الطلب. الـ101 مدفوع والـ103 ملغي. لو مصدر الدفع متأخر، لازم كمان وقت إتاحة الدفع يكون قبل القرار. لو الـData فيها يوم بس ومفيش ساعة، مقدرش أفترض ترتيب طلبين في نفس اليوم من غير معلومة إضافية.

اتفق على سياسة واضحة للطلبات في نفس اليوم، وخلي كود الـTraining وكود الاستخدام الحي يطبقوها. اختبر نفس 10 حالات في الناحيتين وقارن كل Feature. سجل وقت القطع وإصدار الكود ونسخة المدخلات عشان تعرف تعيد التجربة.

### Worked example

لو الـModel بيدخل له إنفاق آخر 30 يوم، احسب لكل طلب الفترة من t ناقص 30 يوم لحد قبل t. في الإنتاج استخدم نفس العملة والتوقيت وتعريف المدفوع. اختبر مخرجات الكود المقترح بالـAI بData مصغرة.

### Lab files

[practice.py](practice.py)

```python
from pathlib import Path
data = Path(__file__).resolve().parents[2] / 'data'
import csv
with (data / 'orders.csv').open(encoding='utf-8', newline='') as f:
    orders = list(csv.DictReader(f))
current = next(r for r in orders if r['id']=='105')
history = [r for r in orders if r['customer_id']==current['customer_id']
           and r['day'] < current['day'] and r['status']=='paid']
# This fixture covers only three days.
print(sum(int(r['amount']) for r in history))
assert len(history)==1
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
120
```

### Follow the code

[trace.py](trace.py)

```python
events=[(8,8,50),(9,11,20),(12,12,80)]
decision=10
print(sum(v for happened,available,v in events if happened<decision))
print(sum(v for happened,available,v in events if happened<decision and available<decision))
```

#### Output

```text
70
50
```

الساعات هنا من نفس اليوم. أول حساب شاف حدث متأخر قبل ما يبقى متاح فعليًا.

### Try it yourself

احسب إنفاق العميل 1 قبل طلب 105 بData المثال واشرح إدخال الطلب الحالي.

<details>
<summary>Show walkthrough</summary>

قبل 105 فيه 101 مدفوع بـ120 و103 ملغي. الناتج 120. إدخال 105 يرفعها إلى 200 بمعلومة لسه خارج النافذة.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 16](../../Quizzes/16.md) · [Module assignment · 10](../../Assignments/10.md)

[← 64](../../Lectures/64-ai-and-machine-learning/README.md) · [All sessions](../../README.md) · [66 →](../../Lectures/66-responsible-ai-and-retrieval/README.md)
