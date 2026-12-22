# 31 · NumPy Arrays

Advanced Python　/　[← 30](../../Lectures/30-scd-and-olap/README.md) · [All sessions](../../README.md) · [32 →](../../Lectures/32-broadcasting-and-statistics/README.md)

## ليه بضرب قائمة في 2 فتتكرر بدل ما الأرقام تتضاعف؟

List بتكرر عناصرها مع الضرب في عدد صحيح. ndarray بيطبق العملية على كل عنصر. shape أبعاد الـArray وdtype نوع العناصر. Vectorization بتنقل شغل كتير من حلقات Python لعمليات على الـArrays.

## Memory, views and copies

عندي 6 قراءات جاية من جهازين. أول 3 من جهاز A والتلاتة اللي بعدهم من B. عايز أخزنهم في شكل يخليني أحسب متوسط كل جهاز ومتوسط كل لحظة. أول قرار أعتبر الجهاز Row واللحظة Column. القرار ده لازم يبقى واضح للي هيقرأ الـArray لأن الأرقام مش شايلة أسماء زي الـDataFrame.

```python
import numpy as np

flat = np.array([10, 20, 30, 100, 200, 300], dtype=np.int32)
readings = flat.reshape(2, 3)
print(readings.mean(axis=1))
print(readings.mean(axis=0))
print(readings.nbytes)
```

أول متوسطين 20 و200. متوسط اللحظة الأولى (10 + 100) على 2 يساوي 55، واللي بعدها 110 ثم 165. عندنا 6 عناصر كل عنصر 32 bit يعني 4 Bytes. الرقم اللي هيتطبع 24 هو مساحة عناصر الـArray، مش إجمالي تكلفة كل حاجة في الـPython Process.

### Change a slice and follow the effect

```python
import numpy as np
flat = np.array([10, 20, 30, 100, 200, 300], dtype=np.int32)
readings = flat.reshape(2, 3)
first_device = readings[0, :]
saved = first_device.copy()
first_device[1] = 999
print(readings[0, 1], flat[1], saved[1])
print(np.shares_memory(readings, first_device))
```

الناتج 999 و999 و20. في المثال ده reshape قدر يقدّم شكل مختلف لنفس الذاكرة، والـSlice الأساسية رجّعت View بتشاور على جزء منها. أي كتابة من المنظر ده أثرت على الأصل. النسخة الوحيدة اللي فضلت محتفظة بـ20 هي اللي عملنالها copy صريحة. لو بتجهز Baseline عشان تقارن بيها بعد التنظيف، فكر قبل ما تعتمد على مجرد اسم متغير جديد.

فيه حالة تانية شكلها قريب لكن سلوكها مختلف. لو كتبت `picked = readings[[0, 1], 0]` فأنت بتستخدم Advanced Indexing وهتاخد نسخة من القيم المختارة. عدّل picked واطبع readings. ساعتها هتفهم ليه مش كل تعبير فيه أقواس بيرجع نفس نوع العلاقة بالذاكرة.

قبل ما تكمل جرّب نفس القراءات لكن بترتيب وصول A ثم B لكل لحظة. هتبقى 10 و100 و20 و200 و30 و300. اعمل reshape(3,2) وبعدها T. لو استخدمت نفس reshape القديمة، الحسابات هتشتغل عادي وتخلط جهازين في نفس الـRow.

## Shape before arithmetic

كل مرة أشوف Array بسأل إيه اللي بيتحرّك مع زيادة كل Index. في مثال فرعين ويومين a[1,0] يعني تاني فرع وأول يوم. NumPy بيبدأ العد من صفر. النقطتين في a[:,0] معناهم كل الفروع لأول يوم.

لما تعمل sum(axis=0) كأنك بتشيل بُعد الفروع بالجمع وبتسيب نتيجة لكل يوم. في Array 2×3 هتاخد 3 أرقام. sum(axis=1) يشيل بُعد الأيام فيفضل رقمين. قبل ما تطبع الناتج اكتب الـShape المتوقع، دي طريقة سريعة تكشف اتجاه غلط.

reshape بيعيد ترتيب شكل القراءة من غير تغيير عدد العناصر. لو عندي 6 قيم وكتبت reshape(2,-1) يبقى NumPy هتستنتج 3 أعمدة. ده مش زي transpose اللي بيبدل المحاور. بص على مكان الرقم 2 قبل وبعد العمليتين.

### Worked example

صفين للفرعين وأعمدة للأيام، [[10,20],[30,40]]. sum(axis=0) بيلم الـRows ويدي [40,60]، وaxis=1 بيلم الـColumns ويدي [30,70].

### Lab files

[practice.py](practice.py) · [walkthrough.ipynb](walkthrough.ipynb)

```python
import numpy as np
a = np.array([[10,20],[30,40]])
print(a.shape, a.dtype)
print(a.sum(axis=0), a.sum(axis=1))
assert a.sum(axis=1).tolist()==[30,70]
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
(2, 2) int64
[40 60] [30 70]
```

### Follow the code

[trace.py](trace.py)

```python
import numpy as np
a = np.arange(1,7).reshape(2,3)
print(a)
print(a[:,0].shape,a[:,0:1].shape)
print(a.T)
print(a.reshape(3,2))
```

#### Output

```text
[[1 2 3]
 [4 5 6]]
(2,) (2, 1)
[[1 4]
 [2 5]
 [3 6]]
[[1 2]
 [3 4]
 [5 6]]
```

هتلاقي إن أول Row في الـTranspose فيها 1 و4، لكن في reshape فيها 1 و2.

### Try it yourself

كوّن Array 2×3 من 1 إلى 6 واطبع متوسط كل فرع.

<details>
<summary>Show walkthrough</summary>

reshape(2,3) ثم mean(axis=1) يدي [2,5]. عدد العناصر قبل وبعد لازم يفضل 6.

جرّب الكود مستقلًا.

```python
import numpy as np
print(np.arange(1,7).reshape(2,3).mean(axis=1))
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 08](../../Quizzes/08.md) · [Module assignment · 06](../../Assignments/06.md)

[← 30](../../Lectures/30-scd-and-olap/README.md) · [All sessions](../../README.md) · [32 →](../../Lectures/32-broadcasting-and-statistics/README.md)
