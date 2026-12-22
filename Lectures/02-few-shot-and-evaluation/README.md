# 02 · Few Shot and Evaluation

Prompt Engineering　/　[← 01](../../Lectures/01-prompt-design/README.md) · [All sessions](../../README.md) · [03 →](../../Lectures/03-data-engineering-lifecycle/README.md)

## إزاي أعرف إن المثال اللي حطيته ساعد فعلًا؟

Zero-shot يعني تعليمات من غير أمثلة. Few-shot بيضيف أزواج input وoutput عشان يوضح القاعدة. بسيب حالات اختبار برا الأمثلة وأقارن الإجابتين عليها بنفس معيار التصحيح. الـLLM ممكن يخترع قيمة معقولة ودي Hallucination.

## Build a fair test

لو بجرب Prompt بيصنّف Payment Status، أسهل طريقة أضحك بيها على نفسي إني أختبره على نفس الأمثلة اللي وريتهاله. خلّينا نفصل بين المثال اللي بشرح بيه والمثال اللي بحاسب عليه.

اكتب الإجابات المرجعية الأول. هنقبل paid بس، هنرفض cancelled، وأي حاجة مش متفقين عليها تروح review. جرّب «unpaid». لو الـModel بيدور على كلمة paid جوه النص هيتعامل معاها كأنها مدفوعة. أنا محتاج Exact Match بعد trim وlowercase.

قسّم التقييم لاتنين. هل الـOutput ينفع يتقري كـJSON؟ ولو اتقرى، هل الـLabel صح؟ ممكن إجابة صح تتكتب وسط شوية كلام فيفشل الـParser. سجّل الاتنين لوحدهم عشان تعرف تصلح الـPrompt ولا قاعدة التصنيف. في حالة زي دي قاعدة Python بسيطة تنفع تبقى Baseline نقارن بيها.

### Worked example

تصنيف الحالات ممكن يبدأ بـ paid → include وcancelled → exclude. لو بعت refunded لازم يكون فيه اختيار review للحالات غير المعرّفة. براجع كمان إن الناتج بيتقري كـJSON.

### Try it yourself

صمّم 3 اختبارات لتصنيف الحالة مع تجاهل المسافات وحالة الحروف.

<details>
<summary>Show walkthrough</summary>

اختبر « PAID » → include، و«Cancelled» → exclude، و«reversed» → review. احسب نسبة المطابقات واختبر صلاحية صيغة الناتج بشكل مستقل.

</details>

---

[Study guide](../../START.md) · [Data](../../data/README.md) · [Block quiz · 01](../../Quizzes/01.md) · [Module assignment · 01](../../Assignments/01.md)

[← 01](../../Lectures/01-prompt-design/README.md) · [All sessions](../../README.md) · [03 →](../../Lectures/03-data-engineering-lifecycle/README.md)
