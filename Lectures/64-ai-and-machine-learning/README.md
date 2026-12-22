# 64 · AI and Machine Learning

AI for Data Engineers　/　[← 63](../../Lectures/63-ci-and-deployment/README.md) · [All sessions](../../README.md) · [65 →](../../Lectures/65-ai-data-pipelines/README.md)

## إيه علاقة شغل الـData Engineer بدقة موديل بيتوقع تأخير التوصيل؟

AI مجال أوسع من ML اللي بيتعلم أنماط من Data. Deep Learning بيعتمد على شبكات متعددة الطبقات وGenerative AI بيولّد محتوى. Supervised عنده target معروف وUnsupervised بيدور على بنية من غير الهدف ده.

## Define the prediction time

قبل ما تسأل عن الـAlgorithm، اكتب السؤال «لحظة ما العميل يأكد الطلب، هل هيتأخر عن الموعد اللي وعدناه بيه؟». كده عندي Prediction Time واضح. الـLabel هنعرفه بعد التسليم، بس أي Feature لازم تكون متاحة وقت التأكيد.

لو فتحت Table النهارده هتلاقي تاريخ الشحن الفعلي والتقييم ووقت التسليم. دول مغريين لأنهم مرتبطين بالنتيجة لكن مش هيبقوا موجودين وقت الاستخدام. ابني Snapshot للـFeatures عند وقت القرار واربط بيها الـLabels لما تنضج. الطلب المفتوح لسه متقدرش تسميه في الميعاد لمجرد إنه متأخرش لحد دلوقتي.

لو من كل 100 طلب فيه 5 بس متأخرين، موديل بيقول الكل في المعاد هيجيب Accuracy 95% ومش هيلقط ولا تأخير. راجع Recall للتأخيرات وPrecision للتنبيهات عشان تفهم التكلفة على خدمة العملاء.

### Worked example

لو الهدف تأخير الطلب وقت الشراء، المدينة وساعة الشراء متاحين. وقت التسليم الفعلي لسه في المستقبل. إدخاله كميزة اسمه Data Leakage ويدي دقة وهمية. الـLabel نفسه ممكن يتحسب بعد التسليم.

### Follow the code

[trace.py](trace.py)

```python
actual={2,4,6,8,12}
alerts=set(range(1,11))
tp=len(actual & alerts)
print('precision',tp/len(alerts))
print('recall',tp/len(actual))
print('missed',sorted(actual-alerts))
```

#### Output

```text
precision 0.4
recall 0.8
missed [12]
```

اتأكد إن المقام بيتغيّر حسب السؤال. حالة مفيش تنبيهات محتاجة تتعامل مع المقام صفر.

### Try it yourself

صنّف تاريخ الطلب وتقييم ما بعد التسليم والمدينة وتأخر الطلب إلى features وlabel وحقل مستبعد.

<details>
<summary>Show walkthrough</summary>

استخدم تاريخ الطلب ومدينة معروفة وقت الشراء. التأخر هو الهدف. استبعد التقييم لأنه جه بعد القرار واحسب المؤشرات من الماضي فقط.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 16](../../Quizzes/16.md) · [Module assignment · 10](../../Assignments/10.md)

[← 63](../../Lectures/63-ci-and-deployment/README.md) · [All sessions](../../README.md) · [65 →](../../Lectures/65-ai-data-pipelines/README.md)
