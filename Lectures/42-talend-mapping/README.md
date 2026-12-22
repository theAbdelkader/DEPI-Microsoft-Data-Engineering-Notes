# 42 · Talend Mapping

Data Pipelines　/　[← 41](../../Lectures/41-talend-jobs/README.md) · [All sessions](../../README.md) · [43 →](../../Lectures/43-talend-context-and-recovery/README.md)

## أوصل Data المدينة للمبيعات وأحافظ على الطلب اللي ملوش تطابق إزاي؟

في tMap عندي Main flow للطلبات وLookup للعملاء. حدّد مفتاح الربط ونوعه وفكر في تعدد التطابق. tFilterRow للفلترة وtJoin لربط أبسط، وtAggregateRow للتجميع.

## A lookup can multiply the main flow

دلوقتي القارئ طلع الخمس طلبات صح، وهنضيف المدينة من ملف العملاء. اسحب قارئ تاني لـcustomers.csv. وصل الأول كـMain والتاني كـLookup في tMap. اسأل نفسك قبل ما تفتح الإعدادات، لو العميل مش موجود هل لازم الطلب يختفي؟ لو تقريرك هيحسب كل الفلوس، ضياع طلب عشان عنوان ناقص قرار خطير.

افتح tMap وسمّي المسارين orders وcustomers. المفتاح customer_id من الطلب بيتقارن مع id من المرجع. راجع النوعين. لو الاتنين نصوص بس واحد فيه مسافات، حدّد في خطوة سابقة إزاي هتوحّد الشكل. تأكد كمان إن عمود id في المرجع مش فاضي، عشان تقدر تعتمد عليه لما تكتشف غياب التطابق.

### Predict the outputs first

خلّينا نجرب بعد حذف العميل 2 من نسخة التدريب بس. عايز أي عملية مش مدفوعة تروح للتدقيق، وأي عملية مدفوعة ناقصها مدينة تروح unresolved. نحسب مبلغ المدينة بس للصفوف المقبولة.

| Order | Status | Lookup | Route |
|---|---|---|---|
| 101 | paid | Cairo | accepted |
| 102 | paid | missing | unresolved |
| 103 | cancelled | Cairo | non_paid |
| 104 | pending | Cairo | non_paid |
| 105 | paid | Cairo | accepted |

لاحظ 104. مرجع العميل 3 موجود في القاهرة فعلًا. المبلغ فاضي بس مفيش داعي تحوّله لرقم قبل اختيار المسار لو مش هتجمع الـpending. حدد كمان حالة missing_amount للـpaid اللي ليهم مرجع ومبلغهم ناقص. خلي أي status جديدة تتسجل كاستثناء في الفحص قبل التوجيه.

### Why the filters need a truth table

مخارج tMap مش لازم تشتغل كأنها if وبعدها else if. لو كل Output ليها Filter منفصل والطلب متحقق فيه شرطين ممكن يروح للاتنين. افترض إن شرط المخرج الأول paid وشرط المخرج التاني المرجع ناقص. الـ102 هيعد مرتين. عدل شرط المقبول عشان يشمل وجود المرجع والمبلغ. اكتب قدام كل حالة كام مخرج مسموح تستقبله.

قبل tAggregateRow راجع الخمس Records موزعين 2 و1 و2. بعده عدد صفوف accepted هيقل لصف مدينة واحد بـ200. لما ترجع العميل 2، توقّع صف القاهرة 200 والجيزة 80. لو ظهر أكتر من تطابق لعميل واحد، افحص المرجع قبل ما تختار Match عشوائي عشان الرقم يظبط.

## Design exclusive outputs

في tMap لما أوصّل الـOrders كـMain والـCustomers كـLookup، باخد كل Row طلب وأدور على العميل المرتبط. خلي نوع customer_id زي نوع id في الناحيتين. لو طرف String فيه مسافات والطرف التاني رقم، ضبط التطابق لازم يسبق التلخيص.

ابدأ بالمخرج الأول non_paid لأي حالة غير مدفوعة. بعده missing_customer للمدفوع من غير تطابق، وaccepted للمدفوع المتطابق بمبلغ معروف. زوّد invalid_amount للمدفوع المتطابق اللي مبلغه ناقص. حدد سياسة للحالة الفاضية. اكتب شروط منفصلة بحيث نفس الصف ما يطلعش مرتين.

في tAggregateRow اعمل Group By للـcity واجمع amount بعد تحويله لرقم. اتأكد من عدد الـRows قبل التجميع. لو جمعت الأول واكتشفت إن القاهرة اتضاعفت، هتضطر ترجع تشوف التكرار حصل قبل الـLookup ولا بعده. احتفظ بالـID لحد نقطة التحقق.

### Worked example

اعمل Left Outer Join ثم مخرج للمدفوع المتطابق وآخر للحالات غير المطابقة. خلّي شروط المخارج متنافية لو هتجمع أعدادها. اجمع المدفوع حسب المدينة بعد التأكد من تفرّد العميل.

```mermaid
flowchart TD
    A[tFileInputDelimited] -->|Main| B[tMap]
    C[Customers] -->|Lookup| B
    B -->|Matched paid| D[tAggregateRow]
    B -->|Missing customer| E[Reject log]
    B -->|Other status| F[Audit]
```

### Try it yourself

احذف العميل 2 من نسخة Lookup وحدد مخرجات المدفوع وغير المدفوع والمفقود.

<details>
<summary>Show walkthrough</summary>

مدفوع مطابق 101 و105 بإجمالي 200، مدفوع بلا مرجع 102 بقيمة 80، وغير مدفوع 103 و104. المجموع 5.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 10](../../Quizzes/10.md) · [Module assignment · 07](../../Assignments/07.md)

[← 41](../../Lectures/41-talend-jobs/README.md) · [All sessions](../../README.md) · [43 →](../../Lectures/43-talend-context-and-recovery/README.md)
