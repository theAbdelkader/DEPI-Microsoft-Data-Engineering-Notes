# 42 · Talend Mapping

Data Pipelines　/　[← 41](../../Lectures/41-talend-jobs/README.md) · [All sessions](../../README.md) · [43 →](../../Lectures/43-talend-context-and-recovery/README.md)

## أوصل Data المدينة للمبيعات وأحافظ على الطلب اللي ملوش تطابق إزاي؟

في tMap عندي Main flow للطلبات وLookup للعملاء. حدّد مفتاح الربط ونوعه وفكر في تعدد التطابق. tFilterRow للفلترة وtJoin لربط أبسط، وtAggregateRow للتجميع.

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
