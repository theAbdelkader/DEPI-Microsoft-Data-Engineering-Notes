# 57 · Synapse Analytics

Microsoft Azure · Theory　/　[← 56](../../Lectures/56-azure-data-factory/README.md) · [All sessions](../../README.md) · [58 →](../../Lectures/58-azure-processing-choices/README.md)

## ليه توزيع الصفوف على وحدات المعالجة يأثر في زمن الـJoin؟

MPP بيقسم الاستعلام على وحدات شغالة بالتوازي. Dedicated SQL Pool له موارد مخصصة، وServerless SQL Pool مناسب لاستعلام ملفات حسب الحاجة. توزيع جدول داخلي في Dedicated مختلف عن تقسيم الملفات حسب التاريخ.

### مثال

Hash على مفتاح موزع كويس ممكن يقلل حركة الربط المتوافق. Round Robin يوزع من غير مراعاة مفاتيح الربط. Replicated مناسب لبعد صغير. COPY INTO وPolyBase من طرق تحميل أو الوصول لبيانات خارجية حسب السياق.

### جرّب بنفسك

اختار توزيع لبعد دول صغير وجدول بيع كبير بيتربط غالبًا بعميل متوازن.

[Quiz 57](../../Quizzes/57.md) · [Assignment 57](../../Assignments/57.md) · [Lab setup](../../START.md)

[← 56](../../Lectures/56-azure-data-factory/README.md) · [All sessions](../../README.md) · [58 →](../../Lectures/58-azure-processing-choices/README.md)
