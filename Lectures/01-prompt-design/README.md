# 01 · Prompt Design

Prompt Engineering　/　[All sessions](../../README.md) · [02 →](../../Lectures/02-few-shot-and-evaluation/README.md)

## لو طلبت من الـModel «احسب المبيعات»، هيحسب الملغي؟

الـPrompt هو وصف المهمة. بكتب الأول الـContext يعني شكل الـData، وبعده المطلوب، والقيود، وشكل الإجابة. أهم سطر عندي هو تعريف المقياس نفسه. كلمة Sales ممكن تعني قيمة الطلبات أو المبالغ المدفوعة.

## From a business question to a testable prompt

تخيّل إن صاحب متجر بعتلك على واتساب «عايز أعرف إحنا عملنا كام امبارح». إنت معاك Excel فيه كل الـOrders، وممكن تبعته لمساعد يكتبلك Query في ثواني. بس خلينا نسيب الـSQL على جنب شوية. جملة «عملنا كام» ممكن يقصد بيها قيمة اللي اتباع، أو اللي اتدفع فعلًا، أو اللي فضل بعد المرتجعات. وكل إجابة فيهم حد في الشركة محتاجها.

عشان أوضح الفرق، افترض إننا فتحنا المتجر الصبح وعندنا طلب من امبارح بـ600 لسه العميل مدفعوش. النهارده العميل دفعه. عميل تاني عمل طلب جديد بـ400 ولسه هيدفع عند الاستلام. وفيه 100 رجعت لعميل تالت كان دافع الأسبوع اللي فات. تعالى نمسك كل حركة ونشوف تأثيرها.

| Event today | New orders | Cash in | Refunds |
|---|---:|---:|---:|
| Payment for yesterday's order | 0 | 600 | 0 |
| New unpaid order | 400 | 0 | 0 |
| Refund on a previous sale | 0 | 0 | 100 |

لو مسؤول المخزن عايز يجهز بضاعة للطلبات الجديدة، هتتكلم عن 400. لو فريق التحصيل عايز يعرف هو استلم كام، هتقول 600. لو بتراجع صافي الحركة النقدية للعمليات دي، هتطرح 100 من 600. عشان كده أول حاجة أعملها في أي Prompt فيها Metric إني أسمّيها وأكتب تعريفها بكلام عادي قبل ما أسمي العمود اللي هحسب منه.

### Where the data runs out

افتح [الـCSV](../../data/orders.csv) ودوّر على وقت الدفع. هتلاقي day وحالة الطلب ومبلغه. في المثال بتاعنا هنتعامل مع day على إنه يوم إنشاء الطلب. لو الـOrder اتعمل الأحد واتدفع التلات، آخر حالة paid مش هتقولك التلات ده كان إمتى. لو الـModel اخترع عمود اسمه paid_at، الـQuery هتفشل وده سهل نلاحظه. الأخطر إنه يستخدم day وتطلع نتيجة شكلها معقول.

أنا هنا محتاج أعلّم المساعد إمتى يقف. جرّب تقارن نتيجة الطلبين دول.

```text
A. Write a daily cash collection query.

B. I need cash received per payment day. The only table is
   orders(id, customer_id, amount, status, day).
   day is the order creation date. An order may be paid later.
   First decide whether the available columns are sufficient.
   If they are not, name the missing event and give a counterexample.
   Do not substitute a different date.
```

الرد المفيد على B ممكن يبقى سطرين من غير كود. محتاجين Payment Event بتاريخ التحصيل والمبلغ ومعرّف العملية، خصوصًا لو الدفع على أقساط. طريقة إثبات إن الـSchema مش مكفية إنك تكتب قصتين يطلع منهم نفس الـRow. في الأولى الدفع تم يوم الإنشاء وفي التانية بعد أسبوع. من غير معلومة زيادة مستحيل تفرق بينهم.

### Turn the answer into a check

دلوقتي غيّر السؤال لحاجة ممكن نحسبها فعلًا. «لكل يوم إنشاء، إجمالي قيمة الطلبات اللي حالتها دلوقتي paid». على الـFixture عندنا يوم 1 يناير يطلع 200، ويوم 3 يطلع 80. طب يوم 2؟ لو طلبت الأيام اللي فيها مبيعات بس مش هيظهر. لو طلبت كل يوم ظهر في الطلبات يبقى موجود بصفر. ولو طلبت كل أيام الشهر محتاج مصدر للتواريخ حتى الأيام اللي مفيهاش طلبات.

دي تفاصيل أنا بحب أكتبها كسطر Expected output. لو لقيت نفسي مش قادر أكتب الناتج على خمس Rows، غالبًا لسه فيه قرار ناقص في السؤال. في آخر التمرين اكتب تعريف يقدر حد تاني يحسبه من غير ما يسألك يقصد إيه بكلمة «امبارح».

## Define the metric first

خلّينا نفترض إن اتنين كتبوا نفس الـPrompt «طلّعلي متوسط البيع». الأول رجّع 93.33 والتاني 140. قبل ما أقول واحد فيهم غلط، هسأل سؤال بسيط. أنا بقسم على عدد الـOrders ولا عدد الـCustomers اللي دفعوا؟

لو فتحت الـCSV هتلاقي 101 و102 و105 حالتهم paid. المبالغ 120 و80 و80. عشان أطلع Average Order Value هقسم 280 على 3. إنما لو جمعت لكل Customer الأول هلاقي 200 للعميل 1 و80 للعميل 2. كده Average Revenue per Paying Customer يطلع 140. نفس الـData ونفس البسط بالظبط.

أنا بكتب الـPrompt على مرحلتين. الأول «قبل ما تكتب SQL، حدد كل Row بيمثل إيه، ومين يدخل في المقام، واسألني لو فيه قرار ناقص». بعد ما نتفق أطلب الـQuery ومعاها الـIDs اللي دخلت في الحساب. كده أقدر أراجع المنطق حتى لو الرقم طلع صح بالصدفة.

### Worked example

جرّب الصياغة دي «عندي orders، صف لكل طلب. اجمع amount للـpaid فقط. رجّع total وmissing_paid، ولو مبلغ مدفوع ناقص اذكر إن الإجمالي جزئي». على بيانات التدريب المتوقع 280 و0.

### Prompt template

```text
Write a PostgreSQL query against orders(id, customer_id, amount, status, day).
One row is one order. Count only status = 'paid'.
Return the known sum, the number of missing paid amounts, and a completeness flag.
Define behavior for an empty input. Do not infer missing amounts.
Include one test that breaks an incorrect query.
```

قارن أي إجابة بـ3 اختبارات. ملفنا يدي 280. ملف كله ملغي يدي مفيش مبيعات مع عدد صفوف مدفوعة صفر. طلب paid بمبلغ NULL لازم يغيّر علامة الاكتمال حتى لو المجموع المعروف ثابت.

### Try it yourself

اكتب Prompt يحسب متوسط الطلب المدفوع مع حالة مفيش مبيعات.

<details>
<summary>Show walkthrough</summary>

«استخدم صف واحد لكل order id، اقسم إجمالي المدفوع على عدد الطلبات المدفوعة المكتملة القيمة، اعرض عدد القيم المفقودة، ورجّع null لو المقام صفر». المتوقع 93.33 بالتقريب.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 01](../../Quizzes/01.md) · [Module assignment · 01](../../Assignments/01.md)

[All sessions](../../README.md) · [02 →](../../Lectures/02-few-shot-and-evaluation/README.md)
