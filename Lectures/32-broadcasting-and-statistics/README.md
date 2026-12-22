# 32 · Broadcasting and Statistics

Advanced Python　/　[← 31](../../Lectures/31-numpy-arrays/README.md) · [All sessions](../../README.md) · [33 →](../../Lectures/33-pandas-inspection/README.md)

## خصم مختلف لكل فرع، أضمن إزاي إنه متطبقش على الأيام؟

Broadcasting بيقارن الأبعاد من اليمين. كل بعدين لازم يبقوا متساويين أو واحد منهم 1. متجه (2,) مع جدول (2,2) بيتطبق على الأعمدة. عشان أخصم لكل صف استخدم (2,1).

### مثال

مع [[10,20],[30,40]] ومعاملات [[1],[0.5]] هطلع [[10,20],[15,20]]. وجود NaN ممكن يخلي mean مش رقم. nanmean بيستبعد الناقص فراجع عدد القيم المستخدمة.

### ملفات التطبيق

[practice.py](practice.py)

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على بيانات التدريب.

```text
columns [[10. 10.]
 [30. 20.]]
rows [[10. 20.]
 [15. 20.]]
```

### جرّب بنفسك

طبّق معاملين 1 و0.5 على صفين [2,4,6] و[8,10,12] واحسب المتوسط العام.

[Quiz 32](../../Quizzes/32.md) · [Assignment 32](../../Assignments/32.md) · [Lab setup](../../START.md)

[← 31](../../Lectures/31-numpy-arrays/README.md) · [All sessions](../../README.md) · [33 →](../../Lectures/33-pandas-inspection/README.md)
