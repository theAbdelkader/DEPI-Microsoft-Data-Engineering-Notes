# 55 · Azure Storage and ADLS

Microsoft Azure · Theory　/　[← 54](../../Lectures/54-azure-resource-model/README.md) · [All sessions](../../README.md) · [56 →](../../Lectures/56-azure-data-factory/README.md)

## هل كل الملفات لازم تبقى على نفس فئة التخزين؟

Blob Storage بيحفظ Objects، وADLS Gen2 بيضيف تنظيم هرمي مع خصائص مناسبة لمعالجة البيانات. Access Tier تخص تكلفة التخزين والوصول. Redundancy تخص توزيع النسخ على بنية تحتية مختلفة.

### مثال

ملف النهارده عليه قراءات متكررة، وملف من سنتين ممكن يتطلب وقت استرجاع أطول. قارن Hot وCool وArchive حسب نمط الاستخدام. LRS نسخ محلية، ZRS عبر مناطق توافر وGRS يضيف نسخ جغرافي.

### جرّب بنفسك

اختار سياسة لتقرير يومي محتاج آخر 30 يوم ومراجعة سنوية نادرة.

[Quiz 55](../../Quizzes/55.md) · [Assignment 55](../../Assignments/55.md) · [Lab setup](../../START.md)

[← 54](../../Lectures/54-azure-resource-model/README.md) · [All sessions](../../README.md) · [56 →](../../Lectures/56-azure-data-factory/README.md)
