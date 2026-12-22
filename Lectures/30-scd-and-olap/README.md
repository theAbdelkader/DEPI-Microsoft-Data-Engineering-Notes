# 30 · SCD and OLAP

Data Warehousing　/　[← 29](../../Lectures/29-fact-table-patterns/README.md) · [All sessions](../../README.md) · [31 →](../../Lectures/31-numpy-arrays/README.md)

## العميل انتقل من القاهرة للجيزة. مبيعاته القديمة تتحسب فين؟

في SCD1 بنكتب فوق القيمة القديمة. SCD2 بنقفل النسخة القديمة ونفتح واحدة بمفتاح Surrogate جديد لنفس الـBusiness Key. SCD3 بيحتفظ بعدد محدود من القيم السابقة في أعمدة. اختار حسب سؤال التقرير.

### مثال

نسخة القاهرة صالحة من 1 يناير لحد بداية 1 مارس حصريًا. الجيزة تبدأ 1 مارس. اربط بتاريخ الحدث داخل [start,end). في OLAP بنعمل Roll-up للشهر وDrill-down لليوم وSlice لمدينة. ROLAP بيقرأ علاقات وMOLAP بيعتمد على مكعبات.

### جرّب بنفسك

اختبر انتقال منتصف الليل وسجلات متداخلة لنفس العميل.

[Quiz 30](../../Quizzes/30.md) · [Assignment 30](../../Assignments/30.md) · [Lab setup](../../START.md)

[← 29](../../Lectures/29-fact-table-patterns/README.md) · [All sessions](../../README.md) · [31 →](../../Lectures/31-numpy-arrays/README.md)
