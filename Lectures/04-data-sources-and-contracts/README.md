# 04 · Data Sources and Contracts

Data Engineering Fundamentals　/　[← 03](../../Lectures/03-data-engineering-lifecycle/README.md) · [All sessions](../../README.md) · [05 →](../../Lectures/05-operational-and-analytical-storage/README.md)

## ليه رقم 0017 ممكن يبوظ من غير ما يحصل Error؟

Data الـTable Structured، وJSON فيه مفاتيح مرنة فبنسميه Semi-structured، والتسجيل الصوتي Unstructured. الـSchema بيوصف الأنواع، والـData Contract بيضيف المعنى والوحدة والمفتاح والمسؤول وسياسة التغيير.

## How a contract changes without breaking readers

الـData Contract بيبان مهم أول مرة فريق يغير حاجة صغيرة جدًا عنده وتوقف تقرير عند فريق تاني. افترض إن المصدر بعت أول أسبوع رقم البرج كده `"tower":"0017"`، وبعد التحديث بعت `"tower":17`. في الشاشة الاتنين بيشاوروا لنفس البرج، بس ملف توزيع المناطق عندي مكتوب فيه 0017. بعد الـJoin هتلاقي التغطية قلت فجأة.

أول رد فعل ممكن يكون إني أزوّد أصفار على الشمال لحد أربع خانات. ده حل صحيح بشرط إن العقد بيقول إن كل الأكواد أربع خانات وإن مفيش أكواد مختلفة بتتميز بعدد الأصفار. لو عندنا برج اسمه 17 وبرج تاني اسمه 0017، التحويل لرقم دمج هويتين. حتى لو رجّعت الأصفار مش هتعرف كل قراءة كانت لمين.

### What a field definition should answer

| Field | Accepted example | Decision |
|---|---|---|
| tower_id | 0017 | Four characters, preserved as text |
| sector | B | Unique within the tower |
| interval_start | 2026-01-01T08:00:00Z | UTC, inclusive start |
| traffic_bytes | 0 | Known zero is valid |
| revision | 3 | Higher wins for the same interval |

فيه فرق بين حقل مش موجود وحقل موجود بقيمة null. في رسالة تحديث جزئي ممكن غياب الحقل معناه «سيب القديم»، ووجوده بقيمة null معناه «امسح القيمة القديمة». لو استخدمت get من غير ما تفحص وجود المفتاح، الحالتين ممكن يوصلوا لنفس النتيجة. القرار ده اكتبه بمثالين في العقد.

### Test a change before switching

لو حبيت أغيّر الوحدة من MB لـBytes، أبدأ بإضافة عمود جديد واضح الاسم. طول فترة الانتقال ابعت الاتنين مع بعض وقارن. لو التعريف العشري MB يساوي مليون Byte، قراءة 2.5 MB لازم تدي 2,500,000. لو المصدر كان يقصد MiB يبقى الناتج 2,621,440. الفرق منتظم وممكن يشاور على تعريف وحدة مختلف بدل ما يكون Noise.

بعد ما المستهلكين كلهم ينقلوا للحقل الجديد وتراجع عينة من التقارير، تقدر تحدد تاريخ توقف القديم. وجود فترة التوافق هو اللي بيسمح لفريق المصدر وفريق التقرير ينشروا تغييراتهم في يومين مختلفين من غير ما المستخدم يلاقي فجوة في النص.

## Decide what one record means

قراءة برج كانت 1200 MB الساعة 10 وبقت 1500 الساعة 11. هل الاستهلاك 2700؟ محتاج أعرف الحقل ده Counter تراكمي من آخر Restart ولا حجم كل ساعة لوحدها. نفس الاسم ونفس النوع ممكن يخبّوا فرق كبير.

لو Counter فالاستهلاك بين القراءتين 300. طب الساعة 12 لقيته 40؟ ممكن البرج اتعمله Reset. من غير وقت الـReset أو قراءة قبل ما البرج يفصل مش هعرف أجيب الاستهلاك الحقيقي للفترة. لو اعتبرت الفرق السالب صفر هضيّع استهلاك حصل فعلاً.

في الـContract بكتب unit وtimezone وsampling interval ومعنى الـCounter وإيه اللي بيحصل وقت الـReset. لو المصدر هيبعث قراءتين في نفس الدقيقة لكل Sector لازم sector_id يدخل في الـKey. جرّب العقد على صفين لنفس البرج قبل ما تعتمد عليه.

### Worked example

كود الفرع 0017 لو اتحول لـInteger هيرجع 17. حتى لو الاتنين أرقام شكلًا، الكود معرّف مش كمية. احتفظ بالنص واختبر الطول قبل التحميل.

### Try it yourself

اكتب عقد مصغّر لقراءة برج واحكم على قيمة سالبة.

<details>
<summary>Show walkthrough</summary>

tower_id نص، observed_at توقيت UTC، traffic_mb حجم نقل غير سالب، المفتاح أول حقلين. اعزل السالب مع السبب واتفق مع فريق الشبكات قبل تغيير الوحدة.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 01](../../Quizzes/01.md) · [Module assignment · 01](../../Assignments/01.md)

[← 03](../../Lectures/03-data-engineering-lifecycle/README.md) · [All sessions](../../README.md) · [05 →](../../Lectures/05-operational-and-analytical-storage/README.md)
