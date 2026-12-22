# 32 · Broadcasting and Statistics

Advanced Python　/　[← 31](../../Lectures/31-numpy-arrays/README.md) · [All sessions](../../README.md) · [33 →](../../Lectures/33-pandas-inspection/README.md)

## خصم مختلف لكل فرع، أضمن إزاي إنه متطبقش على الأيام؟

Broadcasting بيقارن الأبعاد من اليمين. كل بعدين لازم يبقوا متساويين أو واحد منهم 1. متجه (2,) مع Table (2,2) بيتطبق على الـColumns. عشان أخصم لكل صف استخدم (2,1).

## Line up the axes

عندي Array مبيعات 2 فرع × 3 أيام وعايز أضرب كل يوم في سعر صرف مختلف. المتجه [1,2,3] شكله (3,) فيتوافق مع آخر محور. كل فرع هيتضرب في نفس أسعار الأيام. لو عايز معامل لكل فرع، محتاج عمود (2,1).

قارن (2,3) مع (2,1) من اليمين. 3 قدام 1 فيتمدد البعد الأصغر منطقيًا، و2 قدام 2 مناسبين. مع (2,) هتقارن 3 بـ2 فتقف. التمدد مش معناه إنك لازم تكرر نسخة فعلية من عوامل الضرب بإيدك.

لو بتقسم كل صف على مجموعه، استخدم sum(axis=1,keepdims=True) عشان يطلع عمود. جهّز ناتج float ومرّر where للمجاميع غير الصفرية في np.divide. حدّد هل الصف الفاضي يمثّل صفر ولا نسبة غير معرّفة.

### Worked example

مع [[10,20],[30,40]] ومعاملات [[1],[0.5]] هطلع [[10,20],[15,20]]. وجود NaN ممكن يخلي mean مش رقم. nanmean بيستبعد الناقص فراجع عدد القيم المستخدمة.

### Lab files

[practice.py](practice.py)

```python
import numpy as np
a = np.array([[10,20],[30,40]])
f = np.array([1.0,0.5])
print('columns', a*f)
print('rows', a*f[:,None])
assert (a*f[:,None]).tolist()==[[10,20],[15,20]]
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
columns [[10. 10.]
 [30. 20.]]
rows [[10. 20.]
 [15. 20.]]
```

### Follow the code

[trace.py](trace.py)

```python
import numpy as np
a=np.array([[2,4,6],[0,0,0]])
s=a.sum(axis=1,keepdims=True)
ratio=np.full(a.shape, np.nan)
np.divide(a,s,out=ratio,where=s!=0)
print(ratio.round(3))
```

#### Output

```text
[[0.167 0.333 0.5  ]
 [  nan   nan   nan]]
```

النسب في أول صف مجموعها 1. الصف التاني مفيش إجمالي نقسم عليه فسيبناه NaN.

### Try it yourself

طبّق معاملين 1 و0.5 على صفين [2,4,6] و[8,10,12] واحسب المتوسط العام.

<details>
<summary>Show walkthrough</summary>

حوّل المعاملات لعمود واضرب. الناتج [2,4,6] و[4,5,6]. المتوسط 27 على 6 يساوي 4.5.

جرّب الكود مستقلًا.

```python
import numpy as np
a = np.array([[2,4,6],[8,10,12]])
print((a*np.array([[1],[0.5]])).mean())
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 08](../../Quizzes/08.md) · [Module assignment · 06](../../Assignments/06.md)

[← 31](../../Lectures/31-numpy-arrays/README.md) · [All sessions](../../README.md) · [33 →](../../Lectures/33-pandas-inspection/README.md)
