# 37 · Python Data Jobs

Advanced Python　/　[← 36](../../Lectures/36-generators-and-files/README.md) · [All sessions](../../README.md) · [38 →](../../Lectures/38-etl-and-elt/README.md)

## السكربت اشتغل عندي. إزاي أعرف إنه آمن لو اتعاد؟

Idempotent يعني تكرار نفس الدفعة يسيب نفس الحالة المطلوبة. افصل التحويل عن الكتابة واختبره بـassert. استخدم معاملات وكتابة بمفتاح معروف. logging يسجل run_id وعدد الـRows من غير أسرار.

## A crash between two statements

افرض إن عندي Batch فيها 100 طلب. الكود بيعمل INSERT لكل واحد وبعدين يكتب في ملف إن الدفعة خلصت. عند الطلب رقم 70 البرنامج وقف. السؤال المهم مش عند أنهي سطر وقف. السؤال كام طلب اتثبت في الـDatabase فعلًا؟ مع Auto-commit ممكن تلاقي 70. لو كل الشغل في Transaction واحدة ولسه مفيش Commit ممكن تلاقي صفر.

جرب المثال ده في الذاكرة من غير Server. هندخل رقمين وبعدين نتعمّد نكرر المفتاح. الـError هيسيب بلوك with، فالـConnection هتتراجع عن الكتابات في المعاملة المفتوحة. إنشاء الجدول هنا تم قبل بداية الإدخال.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE payments(id INTEGER PRIMARY KEY, amount INTEGER)")
try:
    with db:
        db.executemany("INSERT INTO payments VALUES (?,?)",
                       [(1,40),(2,80),(1,40)])
except sqlite3.IntegrityError:
    print("rejected batch")
print(db.execute("SELECT COUNT(*) FROM payments").fetchone()[0])
db.close()
```

المتوقع صفر. لو جبت try وexcept جوه الـwith وبلعت الخطأ من غير ما تعمل Rollback، الـContext Manager ممكن يلاقي البلوك خلص عادي فيعتمد أول عمليتين. مكان معالجة الـException هنا غيّر اللي اتكتب فعلًا. جرّب التعديل على النسخة المؤقتة وشوف الفرق.

### One transaction does not cover every effect

لو بعد كتابة الطلب بعت Email للعميل وبعدين الـCommit فشل، الإيميل مش هيرجع. حل شائع إنك تسجل داخل نفس الـTransaction إن فيه رسالة مطلوبة بمعرّف ثابت. Job منفصلة تراجع الرسائل المطلوبة وتوصلها مع حماية من التكرار. كده على الأقل مش هتطلع رسالة لطلب متسجلش أصلًا. لسه محتاج تتعامل مع حالة إرسال نجح وتسجيل نجاح الإرسال وقع.

في الـLogs اكتب وقت البداية والنهاية والـBatch ID وعدد الـRows اللي اتثبتت فعلًا. فرّق بين attempted وcommitted. لو بتسجل كل محاولة ناجحة قبل الـCommit كأنها نهائية، ممكن الـLog يقول 70 والـDatabase تقول صفر. الفارق ده أول حاجة هتعطلك وقت التحقيق.

## Separate parse and commit

قسم الـJob لـ3 وظائف. واحدة تقرأ، واحدة تحوّل Row وترجع نتيجة أو سبب رفض، وواحدة تكتب Batch. كده أقدر أختبر التحويل من غير Database وأختبر الكتابة لوحدها على نسخة مؤقتة. اكتب Type Hints للمدخلات بس افتكر إنها مش فحص تلقائي وقت التشغيل.

المثال عندنا بيستخدم SQLite محلي. في INSERT مع ON CONFLICT(id) بنحدّث القيمة بالحالة الجديدة. لو كتبت amount = amount + incoming هتضاعف نفس الدفعة مع الإعادة. قبل اعتماد Upsert لازم تعرف المصدر بيبعت الحالة كاملة ولا مقدار تغيير.

لو الـAPI بعت نسخة امبارح بعد نسخة النهارده، المفتاح الفريد لوحده مش هيحميك. قارن source_version أو updated_at واسمح بالتحديث لو النسخة أحدث. سجّل inserted وupdated وignored، عشان تعرف ليه Job قرأ 100 وكتب 5.

### Worked example

في اتصال الـDatabase استخدم Parameters للقيم. bulk load زي COPY مناسب لحجم كبير وبعده تحقق ودمج. threads أو asyncio مناسبين لانتظار I/O وممكن تستخدم processes لحسابات CPU تقيلة بعد القياس.

### Lab files

[practice.py](practice.py)

```python
from pathlib import Path
data = Path(__file__).resolve().parents[2] / 'data'
import csv
with (data / 'orders.csv').open(encoding='utf-8', newline='') as f:
    orders = list(csv.DictReader(f))
# Local standard-library adapter to demonstrate an idempotent load.
import sqlite3
con = sqlite3.connect(':memory:')
con.execute('CREATE TABLE sales(id INTEGER PRIMARY KEY, amount INTEGER, status TEXT)')
for _ in range(2):
    with con:
        con.executemany('''INSERT INTO sales VALUES(?,?,?)
            ON CONFLICT(id) DO UPDATE SET amount=excluded.amount, status=excluded.status''',
            [(r['id'],r['amount'] or None,r['status']) for r in orders])
    result = con.execute("SELECT COUNT(*),SUM(CASE WHEN status='paid' THEN amount END) FROM sales").fetchone()
    print(result)
    assert result==(5,280)
con.close()
```

شغّل `python practice.py` من فولدر المحاضرة. دي نتيجة التشغيل على Data التدريب.

```text
(5, 280)
(5, 280)
```

### Follow the code

[trace.py](trace.py)

```python
import sqlite3
db = sqlite3.connect(':memory:')
db.execute('CREATE TABLE sales (id INTEGER PRIMARY KEY, version INTEGER, amount INTEGER)')
for event in [(1,1,120),(1,2,130),(1,1,120),(1,2,130)]:
    with db:
        db.execute('''INSERT INTO sales VALUES (?,?,?)
        ON CONFLICT(id) DO UPDATE SET version=excluded.version,
        amount=excluded.amount WHERE excluded.version > sales.version''',event)
    print(event,'->',db.execute('SELECT * FROM sales').fetchone())
db.close()
```

#### Output

```text
(1, 1, 120) -> (1, 1, 120)
(1, 2, 130) -> (1, 2, 130)
(1, 1, 120) -> (1, 2, 130)
(1, 2, 130) -> (1, 2, 130)
```

الإصدار الأقدم مبقاش يقدر يكتب فوق الأحدث. المثال بيفترض إن نفس الإصدار معناه نفس المحتوى.

### Try it yourself

حمّل الطلبات مرتين بنفس المفتاح ثم غيّر مبلغ 101 إلى 130 واختبر التحديث.

<details>
<summary>Show walkthrough</summary>

بعد الإعادتين 5 صفوف والمدفوع 280. بعد Upsert على id يفضلوا 5 والمدفوع 290. سجّل عدد الـRows بعد كل تشغيل.

ضيف السطور دي في آخر practice.py قبل con.close().

```python
with con:
    con.execute("UPDATE sales SET amount=? WHERE id=?", (130,101))
assert con.execute("SELECT SUM(amount) FROM sales WHERE status='paid'").fetchone()[0]==290
```

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 09](../../Quizzes/09.md) · [Module assignment · 06](../../Assignments/06.md)

[← 36](../../Lectures/36-generators-and-files/README.md) · [All sessions](../../README.md) · [38 →](../../Lectures/38-etl-and-elt/README.md)
