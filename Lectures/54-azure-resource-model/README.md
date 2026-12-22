# 54 · Azure Resource Model

Microsoft Azure · Theory　/　[← 53](../../Lectures/53-event-time-and-streaming/README.md) · [All sessions](../../README.md) · [55 →](../../Lectures/55-azure-storage-and-adls/README.md)

## لو فريقين بيستخدموا Azure، إزاي أفصل الإدارة والتكاليف؟

الـTenant سياق الهوية، والـSubscription نطاق لإدارة موارد وفوترة، والـResource Group بيجمع موارد بدورة حياة مرتبطة. Resource زي حساب تخزين. IaaS بيديك تحكم أكتر في الجهاز وPaaS بتدير جزء أكبر من التشغيل وSaaS تطبيق جاهز.

## Draw ownership boundaries

ابدأ بالسؤال ده. لو خلّصنا تجربة Spark وحبينا نشيل مواردها، إيه اللي مينفعش يضيع؟ الـRaw Files والتقارير المطلوبة للتدقيق لازم تتفصل في دورة حياتها عن الـCompute المؤقت. تجميع كل شيء في Resource Group واحدة لمجرد إن نفس الشخص عمله ممكن يربط أعمارهم ببعض.

ارسم Azure Subscription جواها مجموعتين للـDev والـProd ومجموعة للتخزين المشترك لو فيه سبب للمشاركة. اكتب جنب كل مورد مين مالكه، إيه الاستخدام، وإمتى نراجعه. الـTags تساعد في توزيع التكلفة لكنها لوحدها مش سياسة صلاحيات.

قبل اختيار استضافة SQL اسأل مين هيدير نظام التشغيل، وهل التطبيق محتاج ميزة على مستوى الـInstance، وإيه وقت التوقف المقبول. لو محتاج تحكم في الـOS هتقبل شغل إدارة أكتر. لو الهدف Database لتطبيق جديد، حل مُدار ممكن يقلل شغل الصيانة.

### Worked example

قاعدة محتاجة تحكم في نظام التشغيل قد يناسبها SQL Server على VM. Azure SQL Database مناسب لما تحتاج قاعدة مُدارة. Managed Instance خيار لو محتاج توافق أوسع مع خصائص instance. راجع متطلبات التطبيق قبل النقل.

### Try it yourself

صمم تقسيم Dev وProd لهما فريقان مع مورد تخزين دائم.

<details>
<summary>Show walkthrough</summary>

افصل موارد كل بيئة بنطاقات واضحة. ضع التخزين طويل العمر بعيد عن موارد التجارب المؤقتة وعيّن الأدوار بأضيق نطاق مناسب.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 13](../../Quizzes/13.md) · [Module assignment · 09](../../Assignments/09.md)

[← 53](../../Lectures/53-event-time-and-streaming/README.md) · [All sessions](../../README.md) · [55 →](../../Lectures/55-azure-storage-and-adls/README.md)
