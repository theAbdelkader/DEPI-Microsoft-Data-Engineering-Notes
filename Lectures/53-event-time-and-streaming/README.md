# 53 · Event Time and Streaming

Big Data Processing　/　[← 52](../../Lectures/52-kafka-consumer-groups/README.md) · [All sessions](../../README.md) · [54 →](../../Lectures/54-azure-resource-model/README.md)

## قراءة الساعة 10 وصلت 10:17. أحسبها في أنهي ربع ساعة؟

Event Time وقت الحدث وProcessing Time وقت معالجته. Tumbling Windows فترات منفصلة وSliding متداخلة. Watermark في المعالجة المتدفقة بيساعد تحدد إمتى تنظّف حالة قديمة بناءً على تقدم وقت الأحداث وسماحية التأخير.

## Windows on paper

ارسم خط وقت وحط Events عند 10:02 و10:09 و10:10 و10:17. في Tumbling Window عشر دقايق هتلاقي أول اتنين في أول فترة وآخر اتنين في التانية. الحد 10:10 محسوب مرة واحدة لأن نهاية الفترة مش داخلة.

لو نفس طول النافذة 10 بس Slide خمس دقايق، الحدث 10:09 يدخل نافذة 10:00 ونافذة 10:05. ده مقصود عشان كل خمس دقايق نسأل عن آخر عشر. جمع نتايج الـWindows المتداخلة كإجمالي يومي هيكرر الأحداث.

لو مفيش Event أحدث وصل، ساعة الجهاز ممكن تتحرك من غير ما الـWatermark المبني على وقت الأحداث يتقدم بنفس الشكل. فرق بين تقرير مؤقت بيتحدث مع كل وصول وبين Final Output مستني إغلاق الفترة. النظام وسياسة الإخراج بيحددوا مصير المتأخر.

### Worked example

قراءة 10:00 تخص [10:00,10:15). لو أكبر وقت حدث 10:30 والسماحية 10 دقايق، الحد التصوري 10:20. النافذة القديمة ممكن تكون اتقفلت بحسب النظام وطريقة الإخراج. حدد مسار تصحيح للمتأخر.

### Try it yourself

اختار سياسة لقياسات بتتأخر 5 دقايق عادة وساعات يوم كامل.

<details>
<summary>Show walkthrough</summary>

اسمح مثلًا بـ10 دقايق للعرض السريع واحتفظ بالخام لإعادة تجميع يومية. اعرض رقم أولي وبعده نسخة مصححة مع وقت النشر.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 13](../../Quizzes/13.md) · [Module assignment · 08](../../Assignments/08.md)

[← 52](../../Lectures/52-kafka-consumer-groups/README.md) · [All sessions](../../README.md) · [54 →](../../Lectures/54-azure-resource-model/README.md)
