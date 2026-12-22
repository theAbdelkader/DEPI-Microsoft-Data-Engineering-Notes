# 05 · Operational and Analytical Storage

Data Engineering Fundamentals　/　[← 04](../../Lectures/04-data-sources-and-contracts/README.md) · [All sessions](../../README.md) · [06 →](../../Lectures/06-batch-and-streaming/README.md)

## ليه منفذش تقرير السنة على نفس قاعدة الكاشير؟

OLTP بيخدم معاملات صغيرة وسريعة زي تسجيل الدفع. OLAP بيقرأ صفوف كتير للتجميع والمقارنة. الـWarehouse بيجمع تاريخ من مصادر مختلفة، والـData Mart جزء مخصص لفريق أو مجال.

### مثال

الـData Lake يحتفظ بملفات متنوعة ونقدر نفسرها وقت القراءة Schema-on-read. في جدول منظم بنفرض شكل البيانات وقت الكتابة Schema-on-write. الـLakehouse بيضيف إدارة جداول ومعاملات فوق تخزين الملفات.

### جرّب بنفسك

اختار مكان لتسجيل الدفع، حفظ صوت مكالمة، وتحليل إيراد سنة.

[Quiz 05](../../Quizzes/05.md) · [Assignment 05](../../Assignments/05.md) · [Lab setup](../../START.md)

[← 04](../../Lectures/04-data-sources-and-contracts/README.md) · [All sessions](../../README.md) · [06 →](../../Lectures/06-batch-and-streaming/README.md)
