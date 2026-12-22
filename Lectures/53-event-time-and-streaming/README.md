# 53 · Event Time and Streaming

Big Data Processing　/　[← 52](../../Lectures/52-kafka-consumer-groups/README.md) · [All sessions](../../README.md) · [54 →](../../Lectures/54-azure-resource-model/README.md)

## قراءة الساعة 10 وصلت 10:17. أحسبها في أنهي ربع ساعة؟

Event Time وقت الحدث وProcessing Time وقت معالجته. Tumbling Windows فترات منفصلة وSliding متداخلة. Watermark في المعالجة المتدفقة بيساعد تحدد إمتى تنظّف حالة قديمة بناءً على تقدم وقت الأحداث وسماحية التأخير.

### مثال

قراءة 10:00 تخص [10:00,10:15). لو أكبر وقت حدث 10:30 والسماحية 10 دقايق، الحد التصوري 10:20. النافذة القديمة ممكن تكون اتقفلت بحسب النظام وطريقة الإخراج. حدد مسار تصحيح للمتأخر.

### جرّب بنفسك

اختار سياسة لقياسات بتتأخر 5 دقايق عادة وساعات يوم كامل.

[Quiz 53](../../Quizzes/53.md) · [Assignment 53](../../Assignments/53.md) · [Lab setup](../../START.md)

[← 52](../../Lectures/52-kafka-consumer-groups/README.md) · [All sessions](../../README.md) · [54 →](../../Lectures/54-azure-resource-model/README.md)
