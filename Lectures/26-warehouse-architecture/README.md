# 26 · Warehouse Architecture

Data Warehousing　/　[← 25](../../Lectures/25-mongodb-documents-and-aggregation/README.md) · [All sessions](../../README.md) · [27 →](../../Lectures/27-grain-and-measures/README.md)

## ليه الـView مش كفاية لإعادة بناء تقرير السنة اللي فاتت؟

الـWarehouse موجه لموضوعات زي البيع، بيوحّد مصادر مختلفة، وبيحتفظ ببعد زمني وData مستقرة للتحليل. الـView العادية بتقرأ حالة المصدر المتاحة. لو المصدر حذف التاريخ مش هتقدر ترجعله بمجرد Query.

## One customer across systems

في نظام الفرع الأول العميل رقمه 17، وفي الفرع التاني 17 ده شخص مختلف. لو كسرت الحدود بين النظامين وعملت UNION للمصدرين هتخلط تاريخ شخصين. أول خطوة في الـIntegration إني أحتفظ بالـSource System مع الـSource ID.

اعمل Mapping من (branch,id) لمفتاح داخلي. لو الفرعين عندهم نفس الشخص برقمين مختلفين، الدمج محتاج قاعدة موثوقة ومعتمدة. تشابه الاسم لوحده مش كفاية. سيب الحالات المشكوك فيها للمراجعة بدل ما تغيّر تقارير قديمة من غير تفسير.

الـWarehouse هنا بيديك تاريخ لمعنى الحقول كمان. مثلًا كلمة gross في مصدر شامل الضريبة وفي التاني قبل الضريبة. بحفظ القيم الأصلية وأطلع قيمة موحدة بتعريف واضح. لو سعر الصرف اتصحح بعد الإقفال، محتاج أعرف هل التقرير بيعرض وقت الإقفال ولا آخر إعادة حساب.

### Worked example

في Three-tier عندي تخزين وتحميل تحت، طبقة تحليل OLAP في النص، وتقارير فوق. Kimball بيبدأ بموديلات أبعاد متوافقة للعمليات، وInmon بمستودع مؤسسي متكامل وبعده Data Marts.

```mermaid
flowchart TD
    A[Operational systems] --> B[ETL]
    B --> C[Warehouse]
    C --> D[OLAP]
    D --> E[Reports]
    D --> F[Ad hoc analysis]
```

### Try it yourself

صمّم مسار لتحليل مبيعات فرعين برموز عملات مختلفة.

<details>
<summary>Show walkthrough</summary>

احتفظ بالمبلغ والعملة الأصليين وتاريخ البيع، اربط بسعر اليوم ثم احسب مبلغ موحد في المستودع. طبقة التحليل تجمعه والتقرير يعرض تاريخ آخر تحديث.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 07](../../Quizzes/07.md) · [Module assignment · 05](../../Assignments/05.md)

[← 25](../../Lectures/25-mongodb-documents-and-aggregation/README.md) · [All sessions](../../README.md) · [27 →](../../Lectures/27-grain-and-measures/README.md)
