# 05 · Operational and Analytical Storage

Data Engineering Fundamentals　/　[← 04](../../Lectures/04-data-sources-and-contracts/README.md) · [All sessions](../../README.md) · [06 →](../../Lectures/06-batch-and-streaming/README.md)

## ليه منفذش تقرير السنة على نفس قاعدة الكاشير؟

OLTP بيخدم معاملات صغيرة وسريعة زي تسجيل الدفع. OLAP بيقرأ صفوف كتير للتجميع والمقارنة. الـWarehouse بيجمع تاريخ من مصادر مختلفة، والـData Mart جزء مخصص لفريق أو مجال.

## Read pattern before storage

تخيل شاشة موظف بتسأل «حالة الطلب 105 إيه؟» وفي نفس اللحظة حد عايز نسبة الإلغاء لكل مدينة آخر سنة. أول سؤال محتاج يوصل لـRow بعينها بسرعة. التاني محتاج يعدّي على جزء كبير من الـData حتى لو النتيجة 20 Row بس.

الـIndex على id هيفيد الأول. في التاني محتاج تاريخ وحالة ومدينة، فقراءة الـColumns دي بس من نسخة تحليلية ممكن تقلّل الـI/O. تكلفة النسخة الإضافية إنك هتدير تحميل وتحديث وتأخير بين المصدر والتقرير. عشان كده بحدد أقصى تأخير مقبول قبل اختيار الـArchitecture.

لو الـOrders اتنسخت 10:00 والـCustomers اتنسخت 09:50، عميل اتسجل 09:55 هيبان كأن ملوش Data. حتى لو كل Table سليمة لوحدها، الـJoin ممكن يغلط. استخدم Snapshot متسقة أو علّم وقت القطع المشترك وراجع الـUnmatched Keys.

### Worked example

الـData Lake يحتفظ بملفات متنوعة ونقدر نفسرها وقت القراءة Schema-on-read. في Table منظم بنفرض شكل الـData وقت الكتابة Schema-on-write. الـLakehouse بيضيف إدارة جداول ومعاملات فوق تخزين الملفات.

### Try it yourself

اختار مكان لتسجيل الدفع، حفظ صوت مكالمة، وتحليل إيراد سنة.

<details>
<summary>Show walkthrough</summary>

الدفع في OLTP بمعاملة، الصوت في Object Storage مع معرّف، والتحليل في Warehouse بربط مفاتيح المصادر وتاريخ الدفع.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 02](../../Quizzes/02.md) · [Module assignment · 01](../../Assignments/01.md)

[← 04](../../Lectures/04-data-sources-and-contracts/README.md) · [All sessions](../../README.md) · [06 →](../../Lectures/06-batch-and-streaming/README.md)
