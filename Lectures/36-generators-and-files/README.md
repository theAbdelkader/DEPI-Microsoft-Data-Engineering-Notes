# 36 · Generators and Files

Advanced Python　/　[← 35](../../Lectures/35-merge-and-groupby/README.md) · [All sessions](../../README.md) · [37 →](../../Lectures/37-python-data-jobs/README.md)

## ملف أكبر من الـRAM، أقرأه إزاي؟

Iterable ينفع أطلب منه Iterator. الـIterator بيفتكر وصل لفين. الدالة اللي فيها yield بتطلع عنصر وتستنى. مع with الملف بيتقفل عند الخروج. list comprehension مناسبة لو الناتج ينفع يتخزن كله.

### مثال

CSV سهل التبادل، JSON مناسب للتداخل، وParquet عمودي مفيد لاختيار أعمدة قليلة. لو هحسب الإجمالي أحتاج عداد ومجموع بس. لو هعمل distinct كامل، مجموعة المفاتيح نفسها ممكن تكبر.

### ملفات التطبيق

[practice.py](practice.py)

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على بيانات التدريب.

```text
280 0
```

### جرّب بنفسك

احسب متوسط المدفوع على دفعتين أحجامهم مختلفة من غير تخزين كل الطلبات.

[Quiz 36](../../Quizzes/36.md) · [Assignment 36](../../Assignments/36.md) · [Lab setup](../../START.md)

[← 35](../../Lectures/35-merge-and-groupby/README.md) · [All sessions](../../README.md) · [37 →](../../Lectures/37-python-data-jobs/README.md)
