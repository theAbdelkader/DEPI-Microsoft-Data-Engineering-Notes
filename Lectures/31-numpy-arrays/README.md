# 31 · NumPy Arrays

Advanced Python　/　[← 30](../../Lectures/30-scd-and-olap/README.md) · [All sessions](../../README.md) · [32 →](../../Lectures/32-broadcasting-and-statistics/README.md)

## ليه بضرب قائمة في 2 فتتكرر بدل ما الأرقام تتضاعف؟

List بتكرر عناصرها مع الضرب في عدد صحيح. ndarray بيطبق العملية على كل عنصر. shape أبعاد المصفوفة وdtype نوع العناصر. Vectorization بتنقل شغل كتير من حلقات Python لعمليات على المصفوفات.

### مثال

صفين للفرعين وأعمدة للأيام، [[10,20],[30,40]]. sum(axis=0) بيلم الصفوف ويدي [40,60]، وaxis=1 بيلم الأعمدة ويدي [30,70].

### ملفات التطبيق

[practice.py](practice.py) · [walkthrough.ipynb](walkthrough.ipynb)

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على بيانات التدريب.

```text
(2, 2) int64
[40 60] [30 70]
```

### جرّب بنفسك

كوّن مصفوفة 2×3 من 1 إلى 6 واطبع متوسط كل فرع.

[Quiz 31](../../Quizzes/31.md) · [Assignment 31](../../Assignments/31.md) · [Lab setup](../../START.md)

[← 30](../../Lectures/30-scd-and-olap/README.md) · [All sessions](../../README.md) · [32 →](../../Lectures/32-broadcasting-and-statistics/README.md)
