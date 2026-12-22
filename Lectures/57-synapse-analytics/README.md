# 57 · Synapse Analytics

Microsoft Azure · Theory　/　[← 56](../../Lectures/56-azure-data-factory/README.md) · [All sessions](../../README.md) · [58 →](../../Lectures/58-azure-processing-choices/README.md)

## ليه توزيع الـRows على وحدات المعالجة يأثر في زمن الـJoin؟

MPP بيقسم الـQuery على وحدات شغالة بالتوازي. Dedicated SQL Pool له موارد مخصصة، وServerless SQL Pool مناسب لتشغيل Queries على ملفات حسب الحاجة. توزيع Table داخلي في Dedicated مختلف عن تقسيم الملفات حسب التاريخ.

## Estimate data movement

تخيّل 4 وحدات معالجة للتبسيط. لو عندي 1000 Order متوزعين 250 لكل وحدة، ممكن الكل يخلص في وقت قريب. لو وزعت بالـStatus و900 طلب بنفس الحالة، جزء واحد هياخد على الأقل 900، وباقي الوحدات تستناه.

لو جدولين كبار بيتربطوا على customer_id واتوزعوا بشكل متوافق على المفتاح ده، كتير من الـMatches ممكن تتم محليًا. لو واحد اتوزع على order_id والتاني customer_id ممكن تحتاج تعيد توزيع Data وقت التنفيذ. اسأل عن تكرار الـJoin وحجم المنقول.

في Serverless SQL Pool لما أقرأ ملفات خارجية باهتم بحجم القراءة وتنظيم الـLake. في Dedicated بتظهر قرارات توزيع الـTables المحمّلة وإدارة السعة. Partition بتاريخ وتوزيع بمفتاح مش شرط يكونوا نفس القرار.

### Worked example

Hash على مفتاح موزع كويس ممكن يقلل حركة الربط المتوافق. Round Robin يوزع من غير مراعاة مفاتيح الربط. Replicated مناسب لبعد صغير. COPY INTO وPolyBase من طرق تحميل أو الوصول لData خارجية حسب السياق.

### Try it yourself

اختار توزيع لبعد دول صغير وTable بيع كبير بيتربط غالبًا بعميل متوازن.

<details>
<summary>Show walkthrough</summary>

فكّر في Replicated للدول وHash على customer_id للبيع مع Table متوافق. اختبر توزيع أحجام العملاء وحركة الـData قبل القرار.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 14](../../Quizzes/14.md) · [Module assignment · 09](../../Assignments/09.md)

[← 56](../../Lectures/56-azure-data-factory/README.md) · [All sessions](../../README.md) · [58 →](../../Lectures/58-azure-processing-choices/README.md)
