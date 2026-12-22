# 02 · Few Shot and Evaluation

Prompt Engineering　/　[← 01](../../Lectures/01-prompt-design/README.md) · [All sessions](../../README.md) · [03 →](../../Lectures/03-data-engineering-lifecycle/README.md)

## إزاي أعرف إن المثال اللي حطيته ساعد فعلًا؟

Zero-shot يعني تعليمات من غير أمثلة. Few-shot بيضيف أزواج input وoutput عشان يوضح القاعدة. بسيب حالات اختبار برا الأمثلة وأقارن الإجابتين عليها بنفس معيار التصحيح. الـLLM ممكن يخترع قيمة معقولة ودي Hallucination.

### مثال

تصنيف الحالات ممكن يبدأ بـ paid → include وcancelled → exclude. لو بعت refunded لازم يكون فيه اختيار review للحالات غير المعرّفة. براجع كمان إن الناتج بيتقري كـJSON.

### جرّب بنفسك

صمّم 3 اختبارات لتصنيف الحالة مع تجاهل المسافات وحالة الحروف.

[Quiz 02](../../Quizzes/02.md) · [Assignment 02](../../Assignments/02.md) · [Lab setup](../../START.md)

[← 01](../../Lectures/01-prompt-design/README.md) · [All sessions](../../README.md) · [03 →](../../Lectures/03-data-engineering-lifecycle/README.md)
