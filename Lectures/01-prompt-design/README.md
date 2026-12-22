# 01 · Prompt Design

Prompt Engineering　/　[All sessions](../../README.md) · [02 →](../../Lectures/02-few-shot-and-evaluation/README.md)

## لو طلبت من الموديل «احسب المبيعات»، هيحسب الملغي؟

الـPrompt هو وصف المهمة. بكتب الأول الـContext يعني شكل البيانات، وبعده المطلوب، والقيود، وشكل الإجابة. أهم سطر عندي هو تعريف المقياس نفسه. كلمة Sales ممكن تعني قيمة الطلبات أو المبالغ المدفوعة.

### مثال

جرّب الصياغة دي «عندي orders، صف لكل طلب. اجمع amount للـpaid فقط. رجّع total وmissing_paid، ولو مبلغ مدفوع ناقص اذكر إن الإجمالي جزئي». على بياناتنا المتوقع 280 و0.

### Prompt جاهز للتجربة

```text
Write a PostgreSQL query against orders(id, customer_id, amount, status, day).
One row is one order. Count only status = 'paid'.
Return the known sum, the number of missing paid amounts, and a completeness flag.
Define behavior for an empty input. Do not infer missing amounts.
Include one test that breaks an incorrect query.
```

قارن أي إجابة بـ3 اختبارات. ملفنا يدي 280. ملف كله ملغي يدي مفيش مبيعات مع عدد صفوف مدفوعة صفر. طلب paid بمبلغ NULL لازم يغيّر علامة الاكتمال حتى لو المجموع المعروف ثابت.

### جرّب بنفسك

اكتب Prompt يحسب متوسط الطلب المدفوع مع حالة مفيش مبيعات.

[Quiz 01](../../Quizzes/01.md) · [Assignment 01](../../Assignments/01.md) · [Lab setup](../../START.md)

[All sessions](../../README.md) · [02 →](../../Lectures/02-few-shot-and-evaluation/README.md)
