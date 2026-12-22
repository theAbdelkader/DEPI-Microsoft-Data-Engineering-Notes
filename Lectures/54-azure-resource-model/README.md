# 54 · Azure Resource Model

Microsoft Azure · Theory　/　[← 53](../../Lectures/53-event-time-and-streaming/README.md) · [All sessions](../../README.md) · [55 →](../../Lectures/55-azure-storage-and-adls/README.md)

## لو فريقين بيستخدموا Azure، إزاي أفصل الإدارة والتكاليف؟

الـTenant سياق الهوية، والـSubscription نطاق لإدارة موارد وفوترة، والـResource Group بيجمع موارد بدورة حياة مرتبطة. Resource زي حساب تخزين. IaaS بيديك تحكم أكتر في الجهاز وPaaS بتدير جزء أكبر من التشغيل وSaaS تطبيق جاهز.

### مثال

قاعدة محتاجة تحكم في نظام التشغيل قد يناسبها SQL Server على VM. Azure SQL Database مناسب لما تحتاج قاعدة مُدارة. Managed Instance خيار لو محتاج توافق أوسع مع خصائص instance. راجع متطلبات التطبيق قبل النقل.

### جرّب بنفسك

صمم تقسيم Dev وProd لهما فريقان مع مورد تخزين دائم.

[Quiz 54](../../Quizzes/54.md) · [Assignment 54](../../Assignments/54.md) · [Lab setup](../../START.md)

[← 53](../../Lectures/53-event-time-and-streaming/README.md) · [All sessions](../../README.md) · [55 →](../../Lectures/55-azure-storage-and-adls/README.md)
