# 01 · Prompt Design

Prompt Engineering　/　[All sessions](../../README.md) · [02 →](../../Lectures/02-few-shot-and-evaluation/README.md)

## لو طلبت من الـModel «احسب المبيعات»، هيحسب الملغي؟

الـPrompt هو وصف المهمة. بكتب الأول الـContext يعني شكل الـData، وبعده المطلوب، والقيود، وشكل الإجابة. أهم سطر عندي هو تعريف المقياس نفسه. كلمة Sales ممكن تعني قيمة الطلبات أو المبالغ المدفوعة.

## Define the metric first

خلّينا نفترض إن اتنين كتبوا نفس الـPrompt «طلّعلي متوسط البيع». الأول رجّع 93.33 والتاني 140. قبل ما أقول واحد فيهم غلط، هسأل سؤال بسيط. أنا بقسم على عدد الـOrders ولا عدد الـCustomers اللي دفعوا؟

لو فتحت الـCSV هتلاقي 101 و102 و105 حالتهم paid. المبالغ 120 و80 و80. عشان أطلع Average Order Value هقسم 280 على 3. إنما لو جمعت لكل Customer الأول هلاقي 200 للعميل 1 و80 للعميل 2. كده Average Revenue per Paying Customer يطلع 140. نفس الـData ونفس البسط بالظبط.

أنا بكتب الـPrompt على مرحلتين. الأول «قبل ما تكتب SQL، حدد كل Row بيمثل إيه، ومين يدخل في المقام، واسألني لو فيه قرار ناقص». بعد ما نتفق أطلب الـQuery ومعاها الـIDs اللي دخلت في الحساب. كده أقدر أراجع المنطق حتى لو الرقم طلع صح بالصدفة.

### Worked example

جرّب الصياغة دي «عندي orders، صف لكل طلب. اجمع amount للـpaid فقط. رجّع total وmissing_paid، ولو مبلغ مدفوع ناقص اذكر إن الإجمالي جزئي». على Dataنا المتوقع 280 و0.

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
