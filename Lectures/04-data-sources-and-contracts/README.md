# 04 · Data Sources and Contracts

Data Engineering Fundamentals　/　[← 03](../../Lectures/03-data-engineering-lifecycle/README.md) · [All sessions](../../README.md) · [05 →](../../Lectures/05-operational-and-analytical-storage/README.md)

## ليه رقم 0017 ممكن يبوظ من غير ما يحصل Error؟

Data الـTable Structured، وJSON فيه مفاتيح مرنة فبنسميه Semi-structured، والتسجيل الصوتي Unstructured. الـSchema بيوصف الأنواع، والـData Contract بيضيف المعنى والوحدة والمفتاح والمسؤول وسياسة التغيير.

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
