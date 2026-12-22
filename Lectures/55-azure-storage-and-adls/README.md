# 55 · Azure Storage and ADLS

Microsoft Azure · Theory　/　[← 54](../../Lectures/54-azure-resource-model/README.md) · [All sessions](../../README.md) · [56 →](../../Lectures/56-azure-data-factory/README.md)

## هل كل الملفات لازم تبقى على نفس فئة التخزين؟

Blob Storage بيحفظ Objects، وADLS Gen2 بيضيف تنظيم هرمي مع خصائص مناسبة لمعالجة الـData. Access Tier تخص تكلفة التخزين والوصول. Redundancy تخص توزيع النسخ على بنية تحتية مختلفة.

## Plan the lifetime of a file

لو التخزين بيوفر تكلفة أقل لكل GB بس كل استرجاع أغلى، القرار مرتبط بعدد مرات القراءة. مثال تعليمي بوحدات افتراضية. التخزين السريع بـ20 شهريًا والقراءة بواحد. البارد بـ8 والقراءة بـ4. الفرق 12 في التخزين و3 لكل قراءة.

عند 4 قراءات الاتنين 24. لو قراءة واحدة البارد 12 والسريع 21. عند 10 قراءات السريع 30 والبارد 48. قبل ما تختار راجع زمن الاسترجاع وأي شروط مدة احتفاظ ونقل. الأرقام دي للتدريب على الحساب بس.

في الـLake افصل raw عن curated ومسار الـRejected. اعمل تنظيم يخدم إعادة يوم واحد من غير مسح تاريخ كبير. وجود نسخة جغرافية مش بديل لتجربة Recovery من تعديل غلط اتنقل لكل النسخ.

### Worked example

ملف النهارده عليه قراءات متكررة، وملف من سنتين ممكن يتطلب وقت استرجاع أطول. قارن Hot وCool وArchive حسب نمط الاستخدام. LRS نسخ محلية، ZRS عبر مناطق توافر وGRS يضيف نسخ جغرافي.

### Try it yourself

اختار سياسة لتقرير يومي محتاج آخر 30 يوم ومراجعة سنوية نادرة.

<details>
<summary>Show walkthrough</summary>

احتفظ بالأحدث في فئة سريعة وانقل الأقدم حسب تكلفة الوصول وزمن الاسترجاع المقبول. متستخدمش الأرشيف لو مطلوب استرجاع فوري.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 14](../../Quizzes/14.md) · [Module assignment · 09](../../Assignments/09.md)

[← 54](../../Lectures/54-azure-resource-model/README.md) · [All sessions](../../README.md) · [56 →](../../Lectures/56-azure-data-factory/README.md)
